"""Frozen-playbook probe: the ACE 7B playbook learned on the first 125 tasks (seed 0) is given,
unchanged, to generators of different sizes, evaluated on the remaining 132 tasks. Each model runs
once without context (static) and once with the playbook (frozen). Runs are resumable.

Usage:  python scripts/run_probe.py [--dry-run]
"""
import ctypes
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
LOGS = os.path.join(ROOT, "results", "logs")
sys.path.insert(0, SRC)
from run import run_name  # noqa: E402

START = 125
PB = "data/playbooks/ace7b_step125.md"
PLACEBO = "data/playbooks/placebo_step125.md"


# Both arms of a model must run on the same GPU. The Qwen2.5-14B pair ran on a Tesla T4.
T4 = "colabT4"


def static(model, tag=""):
    return ["--arm", "static", "--model", model] + (["--tag", tag] if tag else [])


def frozen(model, playbook=PB, tag=""):
    return ["--arm", "frozen", "--model", model, "--playbook", playbook] + (["--tag", tag] if tag else [])


QUEUE = [
    # Qwen2.5-7B wrote the playbook; its static baseline comes from the full-stream run
    frozen("qwen2.5:7b"), frozen("qwen2.5:7b", PLACEBO),
    # Qwen2.5 scaling: 14B / 3B / 1.5B
    static("qwen2.5:14b", tag=T4), frozen("qwen2.5:14b", tag=T4),
    static("qwen2.5:3b"), frozen("qwen2.5:3b"),
    static("qwen2.5:1.5b"), frozen("qwen2.5:1.5b"),
    # another family at two sizes
    static("llama3.1:8b"), frozen("llama3.1:8b"),
    static("llama3.2:3b"), frozen("llama3.2:3b"),
]



def full_args(a):
    return a + ["--seed", "0", "--start-index", str(START)]


def parsed(a):
    import argparse
    p = argparse.ArgumentParser()
    for k in ("--arm", "--model", "--playbook", "--reflector-model", "--curator-model", "--tag"):
        p.add_argument(k, default=None if k != "--tag" else "")
    p.add_argument("--seed", type=int)
    p.add_argument("--start-index", type=int, default=0)
    return p.parse_args(a)


def is_done(name):
    cfg_p = os.path.join(ROOT, "results", name, "config.json")
    ep_p = os.path.join(ROOT, "results", name, "episodes.jsonl")
    if not (os.path.exists(cfg_p) and os.path.exists(ep_p)):
        return False
    with open(cfg_p, encoding="utf-8") as f:
        n = len(json.load(f)["order"])
    with open(ep_p, encoding="utf-8") as f:
        return sum(1 for _ in f) >= n


def ollama():
    exe = shutil.which("ollama") or os.path.expandvars(r"%LOCALAPPDATA%\Programs\Ollama\ollama.exe")
    return exe


def have_model(model):
    out = subprocess.run([ollama(), "list"], capture_output=True, text=True).stdout
    name = model if ":" in model else model + ":latest"
    return any(line.split()[0] == name for line in out.splitlines()[1:] if line.strip())


def keep_awake():
    if os.name == "nt":  # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)


def main():
    dry = "--dry-run" in sys.argv
    queue = QUEUE
    os.makedirs(LOGS, exist_ok=True)
    keep_awake()
    for a in queue:
        args = full_args(a)
        name = run_name(parsed(args))
        if is_done(name):
            print(f"done     {name}")
            continue
        if dry:
            print(f"pending  {name}")
            continue
        model = parsed(args).model
        if not have_model(model):
            print(f"pull     {model}", flush=True)
            subprocess.call([ollama(), "pull", model])
        print(f"run      {name}", flush=True)
        with open(os.path.join(LOGS, name + ".log"), "a", encoding="utf-8") as log:
            code = subprocess.call([sys.executable, "-u", "run.py", *args], cwd=SRC,
                                   stdout=log, stderr=subprocess.STDOUT)
        with open(os.path.join(LOGS, "queue_probe.log"), "a", encoding="utf-8") as q:
            q.write(f"{name} exit={code}\n")
        print(f"exit={code} {name}", flush=True)


if __name__ == "__main__":
    main()
