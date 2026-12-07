"""Online (prequential) evaluation: each task is answered with the context learned from all previous
tasks, scored, and only then used to adapt the context. Resumable via results/<run>/state.json."""
import argparse
import json
import os
import random
import time

from agent import run_episode
from dabench import extract_answers, load_tasks, score
from llm import LLM
from memory import ACEMemory, FrozenMemory, NaiveMemory, StaticMemory, n_tokens
from sandbox import Sandbox

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def make_memory(args):
    if args.arm == "static":
        return StaticMemory()
    if args.arm == "naive":
        return NaiveMemory(LLM(args.model, seed=args.seed, num_predict=1024))
    if args.arm in ("ace", "ace_rag"):
        return ACEMemory(
            reflector_llm=LLM(args.reflector_model or args.model, seed=args.seed, num_predict=1536),
            curator_llm=LLM(args.curator_model or args.model, seed=args.seed, num_predict=1024),
            token_budget=args.token_budget,
            retrieval_k=args.retrieval_k if args.arm == "ace_rag" else None)
    if args.arm == "frozen":
        with open(playbook_path(args), encoding="utf-8") as f:
            return FrozenMemory(f.read())
    raise ValueError(args.arm)


def playbook_path(args):
    return args.playbook if os.path.isabs(args.playbook) else os.path.join(ROOT, args.playbook)


def run_name(args):
    name = f"{args.arm}_{args.model.replace(':', '-')}_s{args.seed}"
    if args.reflector_model:
        name += f"_R-{args.reflector_model.replace(':', '-')}"
    if args.curator_model:
        name += f"_C-{args.curator_model.replace(':', '-')}"
    if args.arm == "frozen":
        name += f"_P-{os.path.splitext(os.path.basename(args.playbook))[0]}"
    if args.start_index:
        name += f"_from{args.start_index}"
    return name + (f"_{args.tag}" if args.tag else "")


def atomic_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False)
    os.replace(tmp, path)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--arm", choices=["static", "naive", "ace", "ace_rag", "frozen"], required=True)
    p.add_argument("--playbook", help="arm frozen: rendered playbook (.md) given unchanged to the generator")
    p.add_argument("--start-index", type=int, default=0,
                   help="skip the first N tasks of the seeded order (held-out evaluation of a playbook "
                        "learned on those N tasks)")
    p.add_argument("--model", default="qwen2.5:7b")
    p.add_argument("--reflector-model")
    p.add_argument("--curator-model")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--limit", type=int)
    p.add_argument("--max-turns", type=int, default=6)
    p.add_argument("--token-budget", type=int, default=4000)
    p.add_argument("--tag", default="")
    p.add_argument("--retrieval-k", type=int, default=10, help="bullets shown to the generator (arm ace_rag)")
    args = p.parse_args()
    if args.arm == "frozen" and not args.playbook:
        p.error("--arm frozen requires --playbook")

    tasks = load_tasks()
    random.Random(args.seed).shuffle(tasks)
    tasks = tasks[args.start_index:]
    if args.limit:
        tasks = tasks[: args.limit]

    out_dir = os.path.join(ROOT, "results", run_name(args))
    os.makedirs(os.path.join(out_dir, "snapshots"), exist_ok=True)
    ep_path = os.path.join(out_dir, "episodes.jsonl")
    tr_path = os.path.join(out_dir, "trajectories.jsonl")
    state_path = os.path.join(out_dir, "state.json")
    atomic_json(os.path.join(out_dir, "config.json"), vars(args) | {"order": [t["id"] for t in tasks]})

    memory = make_memory(args)
    start = 0
    if os.path.exists(state_path):
        with open(state_path, encoding="utf-8") as f:
            st = json.load(f)
        start = st["next_step"]
        memory.load_state(st["memory"])
        # drop any episode lines written after the last checkpoint
        for path in (ep_path, tr_path):
            if os.path.exists(path):
                with open(path, encoding="utf-8") as f:
                    lines = f.readlines()[:start]
                with open(path, "w", encoding="utf-8") as f:
                    f.writelines(lines)
        print(f"Resuming {run_name(args)} at step {start}")

    gen = LLM(args.model, seed=args.seed, num_predict=1024)
    workdir = os.path.join(ROOT, "results", "_sandbox", run_name(args))
    sandbox = Sandbox(workdir)
    correct_so_far = 0
    if start:
        with open(ep_path, encoding="utf-8") as f:
            correct_so_far = sum(json.loads(l)["correct"] for l in f)

    for step in range(start, len(tasks)):
        task = tasks[step]
        t0 = time.time()
        context = memory.context(task) if args.arm == "ace_rag" else memory.context()
        sandbox.close()
        sandbox = Sandbox(workdir)
        episode = run_episode(gen, sandbox, task, context, memory.kind, args.max_turns)
        predicted = extract_answers(episode["final_text"])
        correctness = score(predicted, task["answers"])
        correct = all(correctness.values())
        gen_calls = gen.pop_calls()
        t_gen = time.time() - t0

        mem_log = memory.update(task=task, episode=episode, predicted=predicted,
                                correctness=correctness, step=step + 1, total=len(tasks))
        mem_calls = []
        for attr in ("llm", "reflector", "curator"):
            if hasattr(memory, attr):
                mem_calls += getattr(memory, attr).pop_calls()

        correct_so_far += correct
        rec = {
            "step": step, "id": task["id"], "level": task["level"], "concepts": task["concepts"],
            "file_name": task["file_name"], "n_sub": len(task["answers"]),
            "predicted": predicted, "correctness": correctness, "correct": correct,
            "sub_score": sum(correctness.values()) / len(correctness),
            "answered": bool(predicted),
            "n_code_turns": episode["n_code_turns"], "n_exec_errors": episode["n_exec_errors"],
            "n_premature_answers": episode["n_premature_answers"],
            "context_tokens": n_tokens(context), "gen_calls": gen_calls, "mem_calls": mem_calls,
            "seconds_gen": round(t_gen, 1), "seconds_total": round(time.time() - t0, 1),
            "memory": mem_log,
        }
        with open(ep_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        with open(tr_path, "a", encoding="utf-8") as f:
            f.write(json.dumps({"step": step, "id": task["id"], "messages": episode["messages"][1:],
                                "context": context}, ensure_ascii=False) + "\n")
        if (step + 1) % 25 == 0 or step + 1 == len(tasks):
            with open(os.path.join(out_dir, "snapshots", f"context_step{step + 1:03d}.md"), "w", encoding="utf-8") as f:
                f.write(memory.context())
        atomic_json(state_path, {"next_step": step + 1, "memory": memory.state()})
        print(f"[{run_name(args)}] {step + 1}/{len(tasks)} id={task['id']} correct={correct} "
              f"acc={correct_so_far / (step + 1):.3f} ctx={rec['context_tokens']}tok {rec['seconds_total']}s", flush=True)

    sandbox.close()


if __name__ == "__main__":
    main()
