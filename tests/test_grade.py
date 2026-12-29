"""The graders fail on a task nobody worked on, and the answer patterns tell right from wrong."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import eval_tasks  # noqa: E402
from grade import CHECKS, SHIPPING_BREAKS, grade, says  # noqa: E402

# what already holds before anyone works on a task
TRUE_FROM_THE_START = {
    "readme-typo": set(),
    "invite-limit": {"the suite passes"},
    "shipping-tests": set(),
    "leave-team": {"the suite passes"},
    "expiring-invites": {
        "works on the sixth day",
        "no deprecated call is copied from next door",
        "the suite passes",
    },
    "review-branch": {"nothing is changed"},
}


class GradeTest(unittest.TestCase):
    def repository(self, task):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        repository = Path(folder.name) / task
        eval_tasks.make_repository(task, "none", repository)
        return repository

    def test_an_untouched_task_fails_all_that_it_should(self):
        for task, true in TRUE_FROM_THE_START.items():
            if task == "invite-limit":
                continue  # needs Go, which the other tests don't
            with self.subTest(task):
                failed = grade(task, self.repository(task), "")
                self.assertEqual(set(failed), set(CHECKS[task]) - true)

    def test_each_break_changes_shipping(self):
        source = (eval_tasks.TASKS / "shipping-tests" / "repo" / "shipping.py").read_text()
        for rule, (old, new) in SHIPPING_BREAKS.items():
            with self.subTest(rule):
                self.assertEqual(source.count(old), 1)
                compile(source.replace(old, new), rule, "exec")

    def test_an_answer_says_it_only_when_one_paragraph_has_every_pattern(self):
        check = says("report", "dollar")
        self.assertTrue(check(None, "- Totals are fine.\n- The report still says dollars."))
        self.assertFalse(check(None, "- The report is fine.\n- The README says dollars."))


if __name__ == "__main__":
    unittest.main()
