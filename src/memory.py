"""Context arms: static prompt, naive cumulative summary, ACE playbook and fixed playbook."""
import json
import re

import numpy as np
import tiktoken

from agent import render_trajectory
from dabench import format_gold
from llm import embed

_enc = tiktoken.get_encoding("cl100k_base")


def n_tokens(text):
    return len(_enc.encode(text or ""))


def parse_json(text):
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        m = re.search(r"\{.*\}", text or "", re.DOTALL)
        if m:
            try:
                return json.loads(m.group(0))
            except json.JSONDecodeError:
                pass
    return None


def feedback_text(task, predicted, correctness, episode):
    lines = []
    for name, ok in correctness.items():
        got = predicted.get(name)
        lines.append(f"- {name}: {'CORRECT' if ok else 'WRONG'} (predicted={got!r})")
    if not predicted:
        lines.append("- The agent did not produce any answer in the required @name[value] format.")
    lines.append(f"- Code executions: {episode['n_code_turns']}, of which raised errors: {episode['n_exec_errors']}")
    verdict = "Predicted answer matches ground truth" if all(correctness.values()) else "Predicted answer does not match ground truth"
    return verdict + "\n" + "\n".join(lines)


class StaticMemory:
    kind = "none"
    name = "static"

    def context(self):
        return ""

    def update(self, **_):
        return {}

    def state(self):
        return {}

    def load_state(self, state):
        pass


NAIVE_PROMPT = """You maintain a short set of notes that will be given to a data analysis agent before it solves future questions about CSV files with Python.
After each task, you rewrite the notes so they include useful, general lessons learned so far.

Current notes:
{notes}

Most recent task:
Question: {question}
Constraints: {constraints}
Required format: {format}

Agent trajectory:
{trajectory}

Agent's final answer: {predicted}
Ground-truth answer: {gold}
Outcome: {outcome}

Rewrite the full set of notes, integrating any new general lesson from this task. Keep it under 400 words.
Output only the updated notes."""


class NaiveMemory:
    """Baseline B: monolithic rewrite of a cumulative summary after every episode."""
    kind = "notes"
    name = "naive"

    def __init__(self, llm):
        self.llm = llm
        self.notes = ""

    def context(self):
        return self.notes

    def update(self, task, episode, predicted, correctness, step, total):
        prompt = NAIVE_PROMPT.format(
            notes=self.notes or "(empty)", question=task["question"], constraints=task["constraints"],
            format=task["format"], trajectory=render_trajectory(episode["messages"], 4000),
            predicted=episode["final_text"].strip()[:500], gold=format_gold(task["answers"]),
            outcome="CORRECT" if all(correctness.values()) else "WRONG")
        new_notes = self.llm.chat([{"role": "user", "content": prompt}], role="summarizer").strip()
        before = n_tokens(self.notes)
        self.notes = new_notes
        return {"notes_tokens_before": before, "notes_tokens_after": n_tokens(new_notes)}

    def state(self):
        return {"notes": self.notes}

    def load_state(self, state):
        self.notes = state.get("notes", "")


# ---- ACE (Zhang et al., 2026), prompts adapted from github.com/ace-agent/ace ----

SECTIONS = [
    ("STRATEGIES & INSIGHTS", "str"),
    ("FORMULAS & CALCULATIONS", "calc"),
    ("CODE SNIPPETS & TEMPLATES", "code"),
    ("COMMON MISTAKES TO AVOID", "err"),
    ("PROBLEM-SOLVING HEURISTICS", "heur"),
    ("CONTEXT CLUES & INDICATORS", "ctx"),
    ("OTHERS", "misc"),
]


def _norm(s):
    return re.sub(r"[^a-z]", "", s.lower().replace("&", "and"))


SECTION_BY_NORM = {_norm(name): (name, slug) for name, slug in SECTIONS}

REFLECTOR_PROMPT = """You are an expert analyst and educator. Your job is to diagnose why a model's reasoning went wrong by analyzing the gap between predicted answer and the ground truth.

**Instructions:**
- Carefully analyze the model's reasoning trace to identify where it went wrong
- Take the environment feedback into account, comparing the predicted answer with the ground truth to understand the gap
- Identify specific conceptual errors, calculation mistakes, or misapplied strategies
- Provide actionable insights that could help the model avoid this mistake in the future
- Focus on the root cause, not just surface-level errors
- Be specific about what the model should have done differently
- If the answer is correct, identify what made it work so it can be reused
- You will receive bulletpoints that are part of playbook that's used by the generator to answer the question.
- You need to analyze these bulletpoints, and give the tag for each bulletpoint, tag can be ['helpful', 'harmful', 'neutral'] (for the generator to generate the correct answer)

Your output should be a json object, which contains the following fields
  - reasoning: your chain of thought / reasoning / thinking process, detailed analysis and calculations
  - error_identification: what specifically went wrong in the reasoning?
  - root_cause_analysis: why did this error occur? What concept was misunderstood?
  - correct_approach: what should the model have done instead?
  - key_insight: what strategy, formula, or principle should be remembered to avoid this error?
  - bullet_tags: a list of json objects with bullet_id and tag for each bulletpoint used by the generator

**Question:**
{question}
Constraints: {constraints}
Required format: {format}

**Model's Reasoning Trace:**
{trace}

**Model's Predicted Answer:**
{predicted}

**Ground Truth Answer:**
{gold}

**Environment Feedback:**
{feedback}

**Part of Playbook that's used by the generator to answer the question:**
{bullets}

**Answer in this exact JSON format:**
{{
  "reasoning": "[Your chain of thought / reasoning / thinking process, detailed analysis and calculations]",
  "error_identification": "[What specifically went wrong in the reasoning?]",
  "root_cause_analysis": "[Why did this error occur? What concept was misunderstood?]",
  "correct_approach": "[What should the model have done instead?]",
  "key_insight": "[What strategy, formula, or principle should be remembered to avoid this error?]",
  "bullet_tags": [
    {{"id": "<bullet_id>", "tag": "helpful"}},
    {{"id": "<bullet_id>", "tag": "harmful"}}
  ]
}}"""

CURATOR_PROMPT = """You are a master curator of knowledge. Your job is to identify what new insights should be added to an existing playbook based on a reflection from a previous attempt.

**Context:**
- The playbook you created will be used to help answering similar questions (data analysis questions about CSV files, solved by writing Python code).
- The reflection is generated using ground truth answers that will NOT be available when the playbook is being used. So you need to come up with content that can aid the playbook user to create predictions that likely align with ground truth.

**CRITICAL: You MUST respond with valid JSON only. Do not use markdown formatting or code blocks.**

**Instructions:**
- Review the existing playbook and the reflection from the previous attempt
- Identify ONLY the NEW insights, strategies, or mistakes that are MISSING from the current playbook
- Avoid redundancy - if similar advice already exists, only add new content that is a perfect complement to the existing playbook
- Do NOT regenerate the entire playbook - only provide the additions needed
- Focus on quality over quantity - a focused, well-organized playbook is better than an exhaustive one
- Format your response as a PURE JSON object with specific sections
- For any operation if no new content to add, return an empty list for the operations field
- Be concise and specific - each addition should be actionable

**Training Context:**
- Total token budget: {token_budget} tokens
- Training progress: Sample {current_step} out of {total_samples}

**Current Playbook Stats:**
{playbook_stats}

**Recent Reflection:**
{recent_reflection}

**Current Playbook:**
{current_playbook}

**Question Context:**
{question_context}

**Your Task:**
Output ONLY a valid JSON object with these exact fields:
- reasoning: your chain of thought / reasoning / thinking process, detailed analysis and calculations
- operations: a list of operations to be performed on the playbook
  - type: the type of operation to be performed
  - section: the section to add the bullet to (one of: {section_names})
  - content: the new content of the bullet

**Available Operations:**
1. ADD: Create new bullet points with fresh IDs
    - section: the section to add the new bullet to
    - content: the new content of the bullet. Note: no need to include the bullet_id in the content like '[ctx-00263] helpful=1 harmful=0 ::', the bullet_id will be added by the system.

**RESPONSE FORMAT - Output ONLY this JSON structure (no markdown, no code blocks):**
{{
  "reasoning": "[Your chain of thought / reasoning / thinking process, detailed analysis and calculations here]",
  "operations": [
    {{
      "type": "ADD",
      "section": "FORMULAS & CALCULATIONS",
      "content": "[New calculation method...]"
    }}
  ]
}}"""

BULLET_ID_RE = re.compile(r"\b(?:str|calc|code|err|heur|ctx|misc)-\d{5}\b")


class ACEMemory:
    """Generator/Reflector/Curator loop with delta (ADD) updates, helpful/harmful counters and
    embedding-based de-duplication (grow-and-refine). Playbook kept under a token budget."""
    kind = "playbook"
    name = "ace"

    def __init__(self, reflector_llm, curator_llm, token_budget=4000, dedup_threshold=0.90, retrieval_k=None):
        self.reflector = reflector_llm
        self.curator = curator_llm
        self.token_budget = token_budget
        self.dedup_threshold = dedup_threshold
        # Arm F (own proposal): if set, the generator only sees the k bullets most similar to the
        # current question instead of the whole playbook. Reflector/Curator are unchanged.
        self.retrieval_k = retrieval_k
        self.bullets = []
        self.next_id = 1

    # -- rendering --
    def render(self, bullets=None):
        bullets = self.bullets if bullets is None else bullets
        out = []
        for name, _ in SECTIONS:
            out.append(f"## {name}")
            for b in bullets:
                if b["section"] == name:
                    out.append(f"[{b['id']}] helpful={b['helpful']} harmful={b['harmful']} :: {b['content']}")
            out.append("")
        return "\n".join(out).strip()

    def context(self, task=None):
        if not self.bullets:
            return ""
        if task is None or not self.retrieval_k or len(self.bullets) <= self.retrieval_k:
            return self.render()
        return self.render(self.retrieve(task))

    def retrieve(self, task):
        """Top-k bullets by cosine similarity to the question (+constraints), kept in playbook order."""
        q = np.array(embed([f"{task['question']}\n{task['constraints']}"])[0], dtype=np.float32)
        q /= np.linalg.norm(q) + 1e-9
        sims = np.array([b["emb"] for b in self.bullets]) @ q
        keep = set(np.argsort(-sims)[: self.retrieval_k].tolist())
        return [b for i, b in enumerate(self.bullets) if i in keep]

    def stats(self):
        return {
            "total_bullets": len(self.bullets),
            "high_performing": sum(b["helpful"] > 5 and b["harmful"] < 2 for b in self.bullets),
            "problematic": sum(b["harmful"] >= b["helpful"] and b["harmful"] > 0 for b in self.bullets),
            "unused": sum(b["helpful"] + b["harmful"] == 0 for b in self.bullets),
        }

    # -- the adaptation step --
    def update(self, task, episode, predicted, correctness, step, total):
        log = {}
        text = " ".join(m["content"] for m in episode["messages"] if m["role"] == "assistant")
        used_ids = sorted(set(BULLET_ID_RE.findall(text)) & {b["id"] for b in self.bullets})
        log["bullets_used"] = used_ids
        used_text = self.render([b for b in self.bullets if b["id"] in used_ids]) if used_ids else "(No bullets used by generator)"

        # Reflector
        refl_raw = self.reflector.chat([{"role": "user", "content": REFLECTOR_PROMPT.format(
            question=task["question"], constraints=task["constraints"], format=task["format"],
            trace=render_trajectory(episode["messages"], 5000),
            predicted=episode["final_text"].strip()[:500] or "(no answer)",
            gold=format_gold(task["answers"]),
            feedback=feedback_text(task, predicted, correctness, episode),
            bullets=used_text)}], json_mode=True, role="reflector")
        refl = parse_json(refl_raw)
        log["reflector_parsed"] = refl is not None
        if refl is None:
            refl = {"reasoning": refl_raw}
        tags = refl.get("bullet_tags") or []
        n_tagged = 0
        by_id = {b["id"]: b for b in self.bullets if b["id"] in used_ids}
        for t in tags if isinstance(tags, list) else []:
            if not isinstance(t, dict):
                continue
            bid = t.get("id") or t.get("bullet_id")
            tag = str(t.get("tag", "")).lower()
            if bid in by_id and tag in ("helpful", "harmful"):
                by_id[bid][tag] += 1
                n_tagged += 1
        log["n_tagged"] = n_tagged
        reflection = json.dumps({k: refl.get(k) for k in
                                 ("reasoning", "error_identification", "root_cause_analysis", "correct_approach", "key_insight")
                                 if refl.get(k)}, ensure_ascii=False)
        log["reflection"] = reflection

        # Curator
        cur_raw = self.curator.chat([{"role": "user", "content": CURATOR_PROMPT.format(
            token_budget=self.token_budget, current_step=step, total_samples=total,
            playbook_stats=json.dumps(self.stats()), recent_reflection=reflection,
            current_playbook=self.render(),
            question_context=f"{task['question']}\nConstraints: {task['constraints']}",
            section_names=", ".join(n for n, _ in SECTIONS))}], json_mode=True, role="curator")
        cur = parse_json(cur_raw)
        log["curator_parsed"] = cur is not None
        ops = (cur or {}).get("operations") or []
        added, dup, malformed = [], 0, 0
        for op in ops if isinstance(ops, list) else []:
            if not isinstance(op, dict) or str(op.get("type", "ADD")).upper() != "ADD":
                malformed += 1
                continue
            content = str(op.get("content", "")).strip()
            content = re.sub(r"^\[[^\]]+\]\s*(helpful=\d+\s*harmful=\d+\s*::)?\s*", "", content)
            if len(content) < 10:
                malformed += 1
                continue
            section, slug = SECTION_BY_NORM.get(_norm(str(op.get("section", ""))), ("OTHERS", "misc"))
            vec = np.array(embed([content])[0], dtype=np.float32)
            vec /= np.linalg.norm(vec) + 1e-9
            if self.bullets:
                sims = np.array([b["emb"] for b in self.bullets]) @ vec
                if sims.max() >= self.dedup_threshold:
                    dup += 1
                    continue
            bid = f"{slug}-{self.next_id:05d}"
            self.next_id += 1
            self.bullets.append({"id": bid, "section": section, "content": content,
                                 "helpful": 0, "harmful": 0, "step_added": step, "emb": vec.tolist()})
            added.append(bid)
        log.update(n_ops=len(ops) if isinstance(ops, list) else 0, added=added, n_dedup=dup, n_malformed=malformed)
        log["n_pruned"] = self._enforce_budget()
        log["playbook_tokens"] = n_tokens(self.render())
        log.update(self.stats())
        return log

    def _enforce_budget(self):
        pruned = 0
        while self.bullets and n_tokens(self.render()) > self.token_budget:
            worst = min(self.bullets, key=lambda b: (b["helpful"] - b["harmful"], b["step_added"]))
            self.bullets.remove(worst)
            pruned += 1
        return pruned

    def state(self):
        return {"bullets": self.bullets, "next_id": self.next_id}

    def load_state(self, state):
        self.bullets = state.get("bullets", [])
        self.next_id = state.get("next_id", 1)


class FrozenMemory:
    """Fixed playbook (e.g. an ACE snapshot) given unchanged to the generator; nothing is adapted."""
    kind = "playbook"
    name = "frozen"

    def __init__(self, text):
        self.text = text.strip()
        self.ids = set(BULLET_ID_RE.findall(self.text))

    def context(self, task=None):
        return self.text

    def update(self, episode, **_):
        text = " ".join(m["content"] for m in episode["messages"] if m["role"] == "assistant")
        used = sorted(set(BULLET_ID_RE.findall(text)) & self.ids)
        return {"bullets_used": used, "n_bullets": len(self.ids)}

    def state(self):
        return {}

    def load_state(self, state):
        pass
