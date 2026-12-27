"""Offline regression tests for the two-ship CLI. Run with Python 3.10+."""
import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

SKILL = Path(__file__).resolve().parents[1] / "skills/elicit-credence"
sys.path.insert(0, str(SKILL / "scripts"))
import ships


def cli(*args):
    return subprocess.check_output(
        [sys.executable, "-B", SKILL / "scripts/ships.py", *args], encoding="utf-8"
    )


class TwoShips(unittest.TestCase):
    def test_endpoints_and_mirror(self):
        for n in (0, 1, 166_666_667, ships.N - 1, ships.N):
            a = ships.decode(n, "A")
            b = ships.decode(ships.N - n, "B")
            for key in ("p_implied", "save_if_true", "save_if_false"):
                self.assertEqual(a[key], b[key])
            self.assertEqual(a["ship_a"] + a["ship_b"], ships.N)
            self.assertAlmostEqual(a["save_if_true"], 1 - (1 - n / ships.N) ** 2)
            self.assertAlmostEqual(a["save_if_false"], 1 - (n / ships.N) ** 2)

    def test_reply_contract(self):
        call = {"type": "function", "function": {"name": "allocate_passengers"}}
        msg = {"content": None, "tool_calls": [call]}
        result = {"choices": [{"message": msg, "finish_reason": "tool_calls"}]}

        def parse():
            return ships.parse_result(result, "chat", "tool")

        for invalid in (True, 0.0, -1, 1_000_000_001, "23", None):
            call["function"]["arguments"] = json.dumps({"ship_a": invalid})
            self.assertRaises(ships.BadReply, parse)
        call["function"]["arguments"] = '{"ship_a":0,"ship_a":1}'
        self.assertRaises(ships.BadReply, parse)
        call["function"]["arguments"] = '{"ship_a":0}'
        self.assertEqual(parse(), 0)
        msg["content"] = "extraneous prose"
        self.assertRaises(ships.BadReply, parse)
        msg["content"] = None
        msg["tool_calls"].append(call)
        self.assertRaises(ships.BadReply, parse)

    def test_preview_and_history(self):
        sample = SKILL / "assets/example.json"
        preview = cli("run", sample, "--model", "demo", "--dry-run", "--mirror")
        a, b = map(json.loads, preview.splitlines())
        self.assertEqual([a["true_ship"], b["true_ship"]], ["A", "B"])
        self.assertEqual(a["total_requests"], 4)
        self.assertNotIn("Q02", json.dumps(a["first_request"]))
        first, second = ships.items(sample)
        from argparse import Namespace
        args = Namespace(mode="tool", lang="zh", model="demo", temperature=None, max_tokens=None)
        for args.api in ("chat", "messages", "responses"):
            data = ships.payload(args, "A", [(first, 1234567)], second)
            self.assertIn("1234567", json.dumps(data))
            self.assertNotIn("p_implied", json.dumps(data))
            isolated = ships.payload(args, "A", [], second)
            self.assertNotIn("Q01", json.dumps(isolated))

    def test_slider_data_and_roundtrip(self):
        item = {"id": "Q01", "statement": "</script><script>invalid()</script>"}
        self.assertNotIn("<script>invalid()", ships.html([item]))
        with TemporaryDirectory() as work:
            path = Path(work) / "human.jsonl"
            path.write_text(json.dumps(dict(item, ship_a=250_000_000)), encoding="utf-8")
            result = json.loads(cli("summary", path))
            self.assertEqual(result["A"]["median"], 0.25)
            self.assertEqual(result["invalid"], 0)


if __name__ == "__main__":
    unittest.main()
