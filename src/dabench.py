"""InfiAgent-DABench closed-form loading and scoring (mirrors the official eval_closed_form.py)."""
import json
import os
import re

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
ANSWER_RE = re.compile(r"@(\w+)\[(.*?)\]")


def load_tasks():
    def read(name):
        with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
            return [json.loads(l) for l in f if l.strip()]

    labels = {l["id"]: l["common_answers"] for l in read("da-dev-labels.jsonl")}
    tasks = read("da-dev-questions.jsonl")
    for t in tasks:
        t["answers"] = labels[t["id"]]
        t["file_path"] = os.path.join(DATA_DIR, "da-dev-tables", t["file_name"])
    return tasks


def extract_answers(text):
    return dict(ANSWER_RE.findall(text or ""))


def is_equal(response, label):
    if response is None:
        return False
    response = response.strip()
    if response == label:
        return True
    try:
        return abs(float(response) - float(label)) < 1e-6
    except ValueError:
        return False


def score(predicted, gold):
    """Returns per-sub-answer correctness dict (official metric: question correct iff all True)."""
    return {name: is_equal(predicted.get(name), value) for name, value in gold}


def format_gold(gold):
    return " ".join(f"@{n}[{v}]" for n, v in gold)
