import argparse
import json
import pathlib
import tempfile
import unittest
from unittest import mock

from harness import run as run_mod
from harness.llm import MockClient

ROOT = pathlib.Path(__file__).resolve().parent.parent


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        (self.root / "prompts").mkdir()
        (self.root / "prompts" / "charter.md").write_text((ROOT / "prompts" / "charter.md").read_text())

    def tearDown(self):
        self.tmp.cleanup()

    def go(self, briefings=None):
        a = argparse.Namespace(run_id="t", player_model="mock-player", judge_model="mock-judge", ablation="none",
                               eras=["E1", "E2"], web_search=False, temperature=1.0, seed=0, dry_run=True,
                               client="anthropic", briefings=briefings)
        with mock.patch.object(run_mod, "ROOT", self.root):
            run_mod.Run(a, MockClient(0)).go()
        return self.root / "runs" / "t" / "eras"

    def test_given_briefings_replace_the_judges(self):
        given = self.root / "given"
        given.mkdir()
        for k in ("E1", "E2"):
            (given / f"{k}.md").write_text(f"Fixed world of {k}.")
        eras = self.go(briefings=str(given))
        self.assertEqual((eras / "E1" / "world_briefing.md").read_text().strip(), "Fixed world of E1.")
        self.assertEqual((eras / "E2" / "world_briefing.md").read_text().strip(), "Fixed world of E2.")
        self.assertTrue((eras / "E2" / "judge_briefing.md").is_file())  # kept for the record, unused
        self.assertIn("Fixed world of E2.", json.loads((eras.parent / "logs" / "E2_board.json").read_text())["prompt"])

    def test_without_briefings_the_judge_writes_the_next(self):
        eras = self.go()
        self.assertFalse((eras / "E2" / "judge_briefing.md").exists())
        self.assertTrue((eras / "E2" / "world_briefing.md").read_text().strip())


if __name__ == "__main__":
    unittest.main()
