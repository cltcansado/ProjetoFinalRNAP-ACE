"""ReAct-style data-analysis agent (the ACE 'Generator'): plan -> write code -> observe -> answer."""
import re

from dabench import ANSWER_RE

CODE_RE = re.compile(r"```(?:python|py)?\s*\n(.*?)```", re.DOTALL)

SYSTEM_PROMPT = """You are a data analysis agent. You answer questions about a CSV file by writing and running Python code.

How to work:
- In each turn, write ONE short Python code block (```python ... ```). It is executed in a persistent interpreter (variables survive between turns) and you will see its printed output.
- pandas, numpy, scipy, sklearn and statsmodels are available. Always print() the values you need.
- When you have the result, reply WITHOUT a code block, with a line starting with "Final Answer:" followed by the answer in the exact required @name[value] format.
- Follow the constraints of the question exactly (methods, rounding, filtering).
- You have at most {max_turns} turns.

Example of a final answer for the format "@mean_age[value] where value is rounded to two decimals":
Final Answer: @mean_age[29.70]
{context_block}"""

USER_TEMPLATE = """Question: {question}

Constraints: {constraints}

Required answer format: {format}

The data file is located at: {file_path}"""


def build_context_block(context_text, context_kind):
    if not context_text:
        return ""
    if context_kind == "playbook":
        header = ("\n## PLAYBOOK\nBelow is a curated playbook of strategies, code templates and common mistakes, "
                  "learned from previous tasks. Each bullet has an ID like [abc-00001]. Apply the relevant bullets. "
                  "In your final answer message, also add a line 'Bullets used: <comma-separated IDs>' listing the bullet IDs that helped.\n")
    else:
        header = "\n## NOTES FROM PREVIOUS TASKS\nBelow are notes summarizing lessons learned from previous tasks. Use them when relevant.\n"
    return header + context_text + "\n"


def run_episode(llm, sandbox, task, context_text="", context_kind="none", max_turns=6):
    system = SYSTEM_PROMPT.format(max_turns=max_turns, context_block=build_context_block(context_text, context_kind))
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": USER_TEMPLATE.format(
            question=task["question"], constraints=task["constraints"],
            format=task["format"], file_path=task["file_path"].replace("\\", "/"))},
    ]
    final_text, n_errors, n_code, n_premature = "", 0, 0, 0
    for turn in range(max_turns):
        reply = llm.chat(messages, role="generator")
        messages.append({"role": "assistant", "content": reply})
        code_blocks = CODE_RE.findall(reply)
        if not code_blocks:
            if "Final Answer" in reply or ANSWER_RE.search(reply):
                final_text = reply
                break
            messages.append({"role": "user", "content": "Please either write a ```python``` code block or give the 'Final Answer:' line."})
            continue
        # Code is always executed first; an answer written before seeing the output is not accepted.
        n_code += 1
        output, err = sandbox.run(code_blocks[0])
        n_errors += int(err)
        remaining = max_turns - turn - 1
        note = ""
        if "Final Answer" in reply:
            n_premature += 1
            note += "\nNote: your Final Answer was ignored because it was written before seeing this output. Check the output, then give the Final Answer."
        if remaining == 1:
            note += "\nYou must now give the Final Answer."
        messages.append({"role": "user", "content": f"Execution output:\n{output}{note}"})
    if not final_text:
        # forced answer: model ran out of turns
        messages.append({"role": "user", "content": "Turn limit reached. Reply now with only the 'Final Answer:' line in the required format."})
        final_text = llm.chat(messages, role="generator")
        messages.append({"role": "assistant", "content": final_text})
    return {
        "messages": messages,
        "final_text": final_text,
        "n_code_turns": n_code,
        "n_exec_errors": n_errors,
        "n_premature_answers": n_premature,
    }


def render_trajectory(messages, max_chars=6000):
    """Compact text of the agent trajectory (skips system prompt) for the Reflector / memory updater."""
    parts = []
    for m in messages[1:]:
        tag = "AGENT" if m["role"] == "assistant" else "ENV"
        parts.append(f"[{tag}]\n{m['content'].strip()}")
    text = "\n\n".join(parts)
    if len(text) > max_chars:
        text = text[: max_chars // 3] + "\n...[middle of trajectory truncated]...\n" + text[-2 * max_chars // 3:]
    return text
