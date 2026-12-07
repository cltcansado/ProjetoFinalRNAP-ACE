"""Builds the fixed playbooks used by the frozen-playbook probe (arm `frozen`) in data/playbooks/.

- ace7b_step125:     ACE snapshot after 125 tasks (seed 0, everything in Qwen2.5-7B).
- ace7b_C14_step125: same, but with the Qwen3-14B Curator (longer, more verbose bullets).
- placebo_step125:   same sections, bullet IDs, counters and per-bullet token length as ace7b_step125,
                     but every bullet's content replaced by advice unrelated to data analysis. It
                     separates the effect of *what* the playbook says from the effect of *having* a
                     long playbook in the prompt.

Snapshots at step 125 only saw the first 125 tasks of the seed-0 order, so the probe is evaluated on
the remaining 132 tasks (`--start-index 125`) and never on tasks the playbook was learned from.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from memory import n_tokens  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
OUT = os.path.join(ROOT, "data", "playbooks")
STEP = 125

SOURCES = {
    "ace7b_step125": "ace_qwen2.5-7b_s0",
    "ace7b_C14_step125": "ace_qwen2.5-7b_s0_C-qwen3-14b",
}

PLACEBO = [
    "Water potted plants early in the morning so the soil absorbs moisture before the afternoon heat.",
    "When baking bread, let the dough rest until it roughly doubles in size before shaping it.",
    "Pack the heaviest items at the bottom of a suitcase, close to the wheels, to keep it stable.",
    "Rotate the tyres of a car every ten thousand kilometres so that they wear evenly.",
    "Keep fresh herbs in a glass of water in the fridge, loosely covered with a plastic bag.",
    "Sharpen kitchen knives regularly; a dull blade slips more easily and is more dangerous.",
    "Before painting a wall, fill small holes with spackle and sand the surface smooth.",
    "Store potatoes in a cool, dark place away from onions to stop them from sprouting early.",
    "When hiking, tell someone your route and the time you expect to return.",
    "Descale the kettle with diluted vinegar once a month if you live in an area with hard water.",
    "Fold shirts around a sheet of cardboard to keep a uniform shape in the drawer.",
    "Prune roses in late winter, cutting just above an outward-facing bud.",
    "Let cooked rice cool quickly and refrigerate it within an hour if you plan to keep leftovers.",
    "Clean a cast-iron pan with hot water and a brush, then dry it on the stove and oil it lightly.",
    "Place a rubber band around a stripped screw head to get extra grip with the screwdriver.",
    "Bring a reusable water bottle when travelling and refill it after the security check.",
    "Wash dark clothes inside out in cold water so the colours fade more slowly.",
    "Rinse rice before cooking it to remove excess starch and obtain looser grains.",
    "Put a few grains of rice in the salt shaker to keep the salt from clumping in humid weather.",
    "Check the expiry date of your passport at least six months before an international trip.",
    "Add coffee grounds to compost; they are rich in nitrogen and help the pile decompose.",
    "Use a damp paper towel under a cutting board to keep it from sliding on the counter.",
    "Stretch for a few minutes after a run, while the muscles are still warm.",
    "Keep a small first-aid kit in the car with plasters, antiseptic and painkillers.",
]


def placebo_from(text):
    """Keeps every header, ID and counter; replaces each bullet's content with placebo text of the
    same token length (cycling through PLACEBO deterministically)."""
    out, k = [], 0
    for line in text.splitlines():
        m = re.match(r"^(\[[a-z]+-\d{5}\] helpful=\d+ harmful=\d+ :: )(.*)$", line)
        if not m:
            out.append(line)
            continue
        target = n_tokens(m.group(2))
        words = []
        while n_tokens(" ".join(words)) < target:
            words += PLACEBO[k % len(PLACEBO)].split()
            k += 1
        while len(words) > 1 and n_tokens(" ".join(words)) > target:
            words.pop()
        out.append(m.group(1) + " ".join(words))
    return "\n".join(out)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, run in SOURCES.items():
        with open(os.path.join(RES, run, "snapshots", f"context_step{STEP:03d}.md"), encoding="utf-8") as f:
            text = f.read().strip()
        with open(os.path.join(OUT, name + ".md"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"{name}: {n_tokens(text)} tokens, {text.count(' :: ')} bullets")
        if name == "ace7b_step125":
            placebo = placebo_from(text)
            with open(os.path.join(OUT, "placebo_step125.md"), "w", encoding="utf-8") as f:
                f.write(placebo + "\n")
            print(f"placebo_step125: {n_tokens(placebo)} tokens, {placebo.count(' :: ')} bullets")


if __name__ == "__main__":
    main()
