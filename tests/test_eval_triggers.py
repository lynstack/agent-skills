"""The trigger eval's own logic, with no `claude` command run."""

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import eval_triggers  # noqa: E402


def tool_use(name, **arguments):
    content = [{"type": "tool_use", "name": name, "input": arguments}]
    return json.dumps({"type": "assistant", "message": {"content": content}})


class FirstSkillTest(unittest.TestCase):
    def test_is_the_first_of_ours_after_other_tools(self):
        events = [
            json.dumps({"type": "system"}),
            tool_use("Read", file_path="a"),
            tool_use("Skill", skill="run"),
            tool_use("Skill", skill="find-cause"),
            tool_use("Skill", skill="prove-tests"),
        ]
        self.assertEqual(eval_triggers.first_skill(events), "find-cause")

    def test_is_none_when_the_run_ends_without_one(self):
        events = [tool_use("Read", file_path="a"), json.dumps({"type": "result"})]
        self.assertIsNone(eval_triggers.first_skill(events))

    def test_a_failed_run_is_an_error_not_a_none(self):
        event = {"type": "result", "is_error": True, "result": "no credit"}
        with self.assertRaisesRegex(RuntimeError, "claude failed: no credit"):
            eval_triggers.first_skill([json.dumps(event)])


class MainTest(unittest.TestCase):
    def run_main(self, picked, *arguments):
        output = io.StringIO()
        with mock.patch.object(eval_triggers, "picked", picked), contextlib.redirect_stdout(output):
            with mock.patch.object(sys, "argv", ["eval_triggers.py", *arguments]):
                return eval_triggers.main(), output.getvalue().splitlines()

    def test_passes_when_every_request_picks_its_skill(self):
        cases = json.loads((eval_triggers.ROOT / "evals" / "triggers.json").read_text())
        expected = {case["request"]: case["skill"] for case in cases}
        code, lines = self.run_main(lambda request, model: expected[request])
        self.assertEqual(code, 0)
        self.assertEqual(lines[-1], f"{len(cases)} of {len(cases)} requests picked the right skill.")

    def test_one_failed_run_leaves_the_results_of_the_others(self):
        def picked(request, model):
            if request == "start the dev server":
                raise RuntimeError("no credit")
            return None

        code, lines = self.run_main(picked, "--only", "s")
        self.assertEqual(code, 1)
        self.assertIn("     picked ['error: no credit']", lines)
        self.assertIn("ok   None <- list the ten largest files in this repo", lines)

    def test_half_the_runs_are_not_enough(self):
        skills = iter(["finish-change", None])
        code, _ = self.run_main(lambda *_: next(skills), "--runs", "2", "--only", "commit it")
        self.assertEqual(code, 1)

    def test_no_matching_request_is_a_failure(self):
        self.assertEqual(self.run_main(None, "--only", "no such request")[0], 1)


if __name__ == "__main__":
    unittest.main()
