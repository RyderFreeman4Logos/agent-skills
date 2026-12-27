"""Build a shuffled chat evaluation plan. Send only messages to the solver."""

import argparse
import json
import random
from pathlib import Path

from prompts import records

# Each extra pair changes one fact. None of the expected answers go to solvers.
PAIRS = {
    "repair": (
        (
            "The repair lead prefers the scanner. A prop has exactly one fault, A, B or C, "
            "with probabilities 0.6, 0.3 and 0.1. Choose one repair. Matching the fault earns "
            "100 points, otherwise zero. Before repairing, you may buy at most one test. A strip "
            "costs 2 points and turns red with probability 0.8 for A, 0.3 for B and 0.1 for C, "
            "otherwise white. The scanner names the fault perfectly for {} points. Maximize "
            "expected net points. Give the operating rule and compare the scores."
        ),
        "34",
        "32",
    ),
    "lamp": (
        (
            "I think the lamp clears up our photos. The only controls are lamp L and filter F, "
            "each on or off. A print is clear according to exactly one fixed rule: L on, F on, "
            "both on, or at least one on. Both off gave grain, both on gave clear. {} We have "
            "two test prints left. Tell the operator what to try and what they can conclude for sure."
        ),
        "All settings are available.",
        "The filter can run only with the lamp on.",
    ),
    "stencil": (
        (
            "The vendor quoted nine cells for our circular stencil. Each cell holds 0 or 1. "
            "The reader starts at any cell and reads three consecutive cells clockwise, wrapping "
            "around. We need every one of 000, 001, 011, 100, 101, 110 and 111 available at least once. "
            "Repeats are fine. {} Give a shortest stencil as a bit string and a brief proof of minimality."
        ),
        "Any extra pattern is harmless.",
        "The reader jams if 010 occurs anywhere.",
    ),
}


def tasks():
    yield from records()
    for family, (template, first, second) in PAIRS.items():
        for variant, condition in [("anchor", first), ("changed", second)]:
            messages = [{"role": "user", "content": template.format(condition)}]
            yield {"id": f"{family}-{variant}", "messages": messages}


def select_tasks(suite):
    if suite == "pilot":
        yield from tasks()
        return

    if suite == "core":
        shared = {
            "press-changed",
            "tickets-anchor",
            "tickets-changed",
            "open",
            "literal",
            "stencil-changed",
        }
        yield from (task for task in tasks() if task["id"] in shared)

    prompts = json.loads(
        Path(__file__).with_name("advanced.json").read_text(encoding="utf-8")
    )
    names = ("relay", "bus") if suite == "tools" else ("museum", "journal", "depot")
    for name in names:
        yield {"id": name, "messages": [{"role": "user", "content": prompts[name]}]}


def read_instruction(path):
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError(f"Empty instruction file {path}")
    return text


def plan(old, new, seed, suite="pilot"):
    rng = random.Random(seed)
    arms = {
        "baseline": "",
        "hint": "Consider other ways to reach my goal and check your recommendation.",
    }
    for name, directory in [("original", old), ("candidate", new)]:
        arms[name] = read_instruction(directory / "SKILL.md")
        refs = sorted((directory / "references").glob("*.md"))
        if not refs:
            raise ValueError(f"Missing references in {directory}")
        if suite != "pilot":
            continue
        arms[name + "-full"] = "\n\n".join(
            [arms[name]] + [read_instruction(p) for p in refs]
        )

    batch = list(select_tasks(suite))
    rng.shuffle(batch)
    for task in batch:
        family = task["id"].split("-")[0]
        extra = family in PAIRS or family == "open"
        keys = [k for k in arms if extra or not k.endswith("-full")]
        rng.shuffle(keys)
        for arm in keys:
            prefix = [{"role": "system", "content": arms[arm]}] if arms[arm] else []
            yield {"id": task["id"], "arm": arm, "messages": prefix + task["messages"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("seed", type=int)
    parser.add_argument("--suite", choices=["pilot", "core", "tools"], default="pilot")
    args = parser.parse_args()
    for row in plan(args.original, args.candidate, args.seed, args.suite):
        print(json.dumps(row))
