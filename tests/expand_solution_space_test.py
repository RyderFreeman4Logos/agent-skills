"""Check the pilot contract and the new answer key with just the standard library."""

import hashlib
import itertools
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "evals/expand-solution-space"
SKILL = ROOT / "skills/expand-solution-space"


def run(script, *args):
    return subprocess.check_output([sys.executable, "-B", EVAL / script, *args])


def check_plan():
    pilot = run("prompts.py").replace(b"\r\n", b"\n")
    # Preserve the exact PR #10 inputs, including role boundaries.
    assert (
        hashlib.sha256(pilot).hexdigest()
        == "6400779a272b2fc06cf03e712481f21e8e8e3246b27a52c4dcf9f4e6a2b37cf0"
    )
    tasks = {r["id"]: r["messages"] for r in map(json.loads, pilot.splitlines())}
    with TemporaryDirectory() as tmp:
        old = Path(tmp)
        (old / "SKILL.md").write_text("old")
        (old / "references").mkdir()
        (old / "references" / "ref.md").write_text("old ref")
        raw = run("plan.py", old, SKILL, "2712")
        assert raw == run("plan.py", old, SKILL, "2712")
        assert raw != run("plan.py", old, SKILL, "2713")
        suites = {
            suite: run("plan.py", old, SKILL, "3301", "--suite", suite)
            for suite in ("core", "tools")
        }
        (old / "SKILL.md").write_text("  ")
        invalid = subprocess.run(
            [sys.executable, "-B", EVAL / "plan.py", old, SKILL, "2712"],
            capture_output=True,
            check=False,
        )
        assert invalid.returncode and b"Empty instruction file" in invalid.stderr
        assert not invalid.stdout
    rows = list(map(json.loads, raw.splitlines()))
    assert len(rows) == len({(r["id"], r["arm"]) for r in rows}) == 126
    baseline = {r["id"]: r["messages"] for r in rows if r["arm"] == "baseline"}
    assert len(baseline) == 28 and tasks.items() <= baseline.items()
    conditions = {
        "original": "old",
        "original-full": "old\n\nold ref",
        "hint": "Consider other ways to reach my goal and check your recommendation.",
        "candidate": (SKILL / "SKILL.md").read_text(encoding="utf-8"),
    }
    refs = sorted((SKILL / "references").glob("*.md"))
    conditions["candidate-full"] = conditions["candidate"] + "".join(
        "\n\n" + ref.read_text(encoding="utf-8") for ref in refs
    )
    extra = json.loads((EVAL / "advanced.json").read_text(encoding="utf-8"))
    baseline.update(
        {name: [{"role": "user", "content": text}] for name, text in extra.items()}
    )
    for suite, names in [
        (
            "core",
            {
                "press-changed",
                "tickets-anchor",
                "tickets-changed",
                "open",
                "literal",
                "stencil-changed",
                "journal",
                "museum",
                "depot",
            },
        ),
        ("tools", {"relay", "bus"}),
    ]:
        group = list(map(json.loads, suites[suite].splitlines()))
        assert len(group) == len(names) * 4
        assert {(r["id"], r["arm"]) for r in group} == set(
            itertools.product(names, ("baseline", "hint", "original", "candidate"))
        )
        rows.extend(group)
    for row in rows:
        arm = row["arm"]
        if arm.endswith("-full"):
            assert row["id"] not in tasks or row["id"] == "open"
        prefix = (
            []
            if arm == "baseline"
            else [{"role": "system", "content": conditions[arm]}]
        )
        assert row["messages"] == prefix + baseline[row["id"]]


def check_answers():
    # Joint masses in percentage points, exhaustive choice of repairs for each signal.
    strip = max(red + white - 2 for red in (48, 9, 1) for white in (12, 21, 9))
    assert 60 < 100 - 34 < strip == 67 < 100 - 32

    def clear(lamp, filt):
        return lamp, filt, lamp and filt, lamp or filt

    assert len(set(zip(clear(1, 0), clear(0, 1)))) == 4
    assert clear(1, 0) == (1, 0, 0, 1)

    required = {"000", "001", "011", "100", "101", "110", "111"}
    for banned, example in [(False, "00010111"), (True, "000110111")]:
        for n in range(7, len(example) + 1):
            for cells in itertools.product("01", repeat=n):
                ring = "".join(cells)
                triples = {(ring * 2)[i : i + 3] for i in range(n)}
                feasible = required <= triples and not (banned and "010" in triples)
                assert not feasible or n >= len(example)
                if ring == example:
                    assert feasible


if __name__ == "__main__":
    check_plan()
    check_answers()
