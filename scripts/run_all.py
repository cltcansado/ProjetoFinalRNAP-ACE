"""Runs the 9 experiment runs of the paper sequentially. Runs are resumable."""
import ctypes
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
LOGS = os.path.join(ROOT, "results", "logs")

QUEUE = [
    # seed 0: all arms + role-swap diagnostics
    ["--arm", "static", "--seed", "0"],
    ["--arm", "naive", "--seed", "0"],
    ["--arm", "ace", "--seed", "0"],
    ["--arm", "ace", "--seed", "0", "--reflector-model", "qwen3:14b"],
    ["--arm", "ace", "--seed", "0", "--curator-model", "qwen3:14b"],
    # extra orderings/seeds for the three main arms
    ["--arm", "static", "--seed", "1"],
    ["--arm", "naive", "--seed", "1"],
    ["--arm", "ace", "--seed", "1"],
    # arm F (own proposal): ACE with per-task retrieval of the top-10 bullets
    ["--arm", "ace_rag", "--seed", "0"],
]



def keep_awake():
    if os.name == "nt":  # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)


def main():
    keep_awake()
    os.makedirs(LOGS, exist_ok=True)
    only = sys.argv[1:]  # optional arm filter, e.g. `python scripts/run_all.py ace_rag`
    for args in [a for a in QUEUE if not only or a[1] in only]:
        name = "_".join(a.strip("-").replace(":", "-") for a in args)
        with open(os.path.join(LOGS, name + ".log"), "a", encoding="utf-8") as log:
            code = subprocess.call([sys.executable, "-u", "run.py", *args], cwd=SRC, stdout=log, stderr=subprocess.STDOUT)
        with open(os.path.join(LOGS, "queue.log"), "a", encoding="utf-8") as q:
            q.write(f"{name} exit={code}\n")


if __name__ == "__main__":
    main()
