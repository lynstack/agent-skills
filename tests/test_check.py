"""Each case breaks one thing in a copy of this repository's skills and expects that one problem."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from check import check, check_frontmatter  # noqa: E402

SKILLS = sorted(folder.name for folder in (ROOT / "skills").iterdir() if folder.is_dir())
PLAN = "skills/plan-change/SKILL.md"
REVIEW = "skills/review-game/SKILL.md"
GAME_TEMPLATE = "skills/design-game/assets/design-profile.md"
TEMPLATE = "skills/setup-workflow-profile/assets/workflow-profile.md"


WORKFLOW = ["plan-change", "prove-tests", "find-cause", "finish-change", "setup-workflow-profile"]


def without(name):
    return [skill for skill in SKILLS if skill != name]


def workflow_without(name):
    return [skill for skill in WORKFLOW if skill != name]


# what breaks: (file, text replaced, replacement, the problems expected)
EDITS = {
    "a name that isn't the folder's": (
        PLAN, "name: plan-change", "name: plan-changes",
        ["plan-change: name is 'plan-changes', not its folder's"],
    ),
    "an unknown field": (
        PLAN, "license: MIT", "license: MIT\nversion: 1",
        ["plan-change: 'version' isn't a field of the specification"],
    ),
    "no license": (
        PLAN, "license: MIT\n", "",
        ["plan-change: license is missing: a skill is installed without the repository's LICENSE"],
    ),
    "a colon that breaks the YAML": (
        PLAN, "description: Design", "description: Now: design",
        ["plan-change: description holds ': ' unquoted, which is invalid YAML"],
    ),
    "unclosed frontmatter": (
        PLAN, "license: MIT\n---", "license: MIT",
        ["plan-change: has no SKILL.md with frontmatter"],
    ),
    "a link to a missing file": (
        PLAN, "](references/cases.md)", "](references/case.md)",
        [
            "plan-change: SKILL.md links to a missing file: references/case.md",
            "plan-change: SKILL.md doesn't link to references/cases.md",
        ],
    ),
    "a link out of the skill": (
        PLAN, "# Planning a change", "# Planning a [change](../find-cause/SKILL.md)",
        ["plan-change: SKILL.md links outside the skill: ../find-cause/SKILL.md"],
    ),
    "a skill that doesn't exist": (
        PLAN, "# Planning a change", "# Planning with `prove-test`",
        ["skills/plan-change/SKILL.md names `prove-test`, which isn't a skill here"],
    ),
    "a skill that doesn't exist, in an example": (
        TEMPLATE, "Facts about this project", "`find-causes` about this project",
        [f"{TEMPLATE} names `find-causes`, which isn't a skill here"],
    ),
    "a skill that doesn't exist, in the agent guide": (
        "AGENTS.md", "`find-cause`", "`find-causes`",
        ["AGENTS.md names `find-causes`, which isn't a skill here"],
    ),
    "a skill no eval expects": (
        "evals/triggers.json", '"setup-workflow-profile"', "null",
        [f"evals/triggers.json expects {without('setup-workflow-profile')}, not {SKILLS}"],
    ),
    "a missing file linked from a reference": (
        "skills/plan-change/references/cases.md", "](#services-and-apis)", "](services.md)",
        ["plan-change: cases.md links to a missing file: services.md"],
    ),
    "a link to a part of a bundled file": (
        PLAN, "](references/cases.md)", "](references/cases.md#user-interfaces)", [],
    ),
    "a description in a block": (
        PLAN, "description: Design", "description: > Design",
        ["plan-change: description is a block: write it on one line, so its length is checked"],
    ),
    "no shared introduction": (
        PLAN, "<!-- shared:learn -->", "",
        ["plan-change: has no shared introduction or no list of profile entries"],
    ),
    "no list of profile entries": (
        PLAN, "Profile entries used here:", "Profile entries:",
        ["plan-change: has no shared introduction or no list of profile entries"],
    ),
    "a shared introduction edited in one skill": (
        PLAN, "`git log`.\n<!--", "`git log`!\n<!--",
        [
            "the shared introduction differs between "
            "find-cause, finish-change, plan-change, prove-tests"
        ],
    ),
    "an entry the template doesn't define": (
        PLAN, "used here: **Cases**", "used here: **Case**, **Cases**",
        ["plan-change: the template defines no entry 'Case'"],
    ),
    "an entry used but not listed": (
        PLAN, "# Planning a change", "# Planning: the profile's **Commits**",
        ["plan-change: uses the entry 'Commits' without listing it"],
    ),
    "an entry used by its name alone, but not listed": (
        PLAN, "# Planning a change", "# Planning with **Commits**",
        ["plan-change: uses the entry 'Commits' without listing it"],
    ),
    "an entry listed but not used": (
        PLAN, "used here: **Cases**", "used here: **Commits**, **Cases**",
        ["plan-change: lists the entry 'Commits' but no step uses it"],
    ),
    "a reminder edited in one place": (
        "README.md", "before you write tests", "before you write a test",
        [
            "the line that tells an agent to load the skills differs between README.md, "
            "skills/setup-workflow-profile/SKILL.md, scripts/eval_tasks.py"
        ],
    ),
    "no reminder": (
        "README.md", "Load the `plan-change` skill", "Use the `plan-change` skill",
        ["README.md has no line that tells an agent to load the skills"],
    ),
    "an entry no skill reads": (
        TEMPLATE, "- **Commits**: [the", "- **Moods**: [how]\n- **Commits**: [the",
        ["setup-workflow-profile: no skill reads the entry 'Moods'"],
    ),
    "a skill left out of skills.sh.json": (
        "skills.sh.json", '"find-cause", ', "",
        [
            f"skills.sh.json groups {without('find-cause')}, not {SKILLS}",
            f"README.md lists {WORKFLOW} under 'Workflow', not {workflow_without('find-cause')}",
        ],
    ),
    "a skill grouped twice": (
        "skills.sh.json", '["design-game", ', '["find-cause", "design-game", ',
        [
            f"skills.sh.json groups {sorted([*SKILLS, 'find-cause'])}, not {SKILLS}",
            "README.md lists ['design-game', 'review-game'] under 'Game design', "
            "not ['find-cause', 'design-game', 'review-game']",
        ],
    ),
    "an old name on a README link": (
        "README.md", "[find-cause](", "[debugging](",
        [
            "README.md lists ['plan-change', 'prove-tests', 'debugging -> find-cause', "
            f"'finish-change', 'setup-workflow-profile'] under 'Workflow', not {WORKFLOW}"
        ],
    ),
    "a skill left out of the README": (
        "README.md", "](skills/find-cause/SKILL.md)", "](skills)",
        [f"README.md lists {workflow_without('find-cause')} under 'Workflow', not {WORKFLOW}"],
    ),
    "a group under another heading in the README": (
        "README.md", "## Game design\n", "## For games\n",
        [
            "README.md lists [] under 'Game design', not ['design-game', 'review-game']",
            "README.md lists ['design-game', 'review-game'] under 'For games', not []",
        ],
    ),
    "a home folder": (
        PLAN, "# Planning a change", "# Planning a change in /Users/someone/shop",
        [f"{PLAN} holds what looks private: /Users/someone"],
    ),
    "a key in a reference": (
        "skills/plan-change/references/cases.md", "# Cases by kind of software", "# Cases by kind of software " + "0a" * 16,
        [f"skills/plan-change/references/cases.md holds what looks private: {'0a' * 16}"],
    ),
    "an ad account": (
        PLAN, "# Planning a change", "# Planning ca-app-pub-1234567890123456/1",
        [f"{PLAN} holds what looks private: ca-app-pub-1234567890123456"],
    ),
    "the ad account that Google gives for tests": (
        PLAN, "# Planning a change", "# Planning ca-app-pub-3940256099942544/1712485313", [],
    ),
    "a home folder in the README": (
        "README.md", "## Game design\n", "## Game design\n\n/Users/someone/shop\n",
        ["README.md holds what looks private: /Users/someone"],
    ),
    "a token": (
        PLAN, "# Planning a change", "# Planning ghp_" + "a1" * 18,
        [f"{PLAN} holds what looks private: ghp_{'a1' * 18}"],
    ),
    "a link to a heading that isn't there": (
        "skills/mobile-game-services/references/admob.md",
        "#keep-a-package-out-of-a-platform", "#keep-it-out",
        ["mobile-game-services: admob.md links to a missing heading: unity-builds.md#keep-it-out"],
    ),
    "a shared introduction edited in one game skill": (
        REVIEW, "The game's own documents win", "The game's documents win",
        ["the shared introduction differs between design-game, review-game"],
    ),
    "a game skill without its introduction": (
        REVIEW, "<!-- shared:play -->", "",
        ["review-game: has no shared introduction or no list of profile entries"],
    ),
    "an entry the design profile doesn't define": (
        REVIEW, "used here: **Players**", "used here: **Mood**, **Players**",
        ["review-game: the template defines no entry 'Mood'"],
    ),
    "a design profile entry no game skill reads": (
        GAME_TEMPLATE, "- **Never**: [what", "- **Mood**: [how]\n- **Never**: [what",
        ["design-game: no skill reads the entry 'Mood'"],
    ),
    "a copied reference edited in one skill": (
        "skills/review-game/references/evidence.md", "# Evidence\n", "# Proof\n",
        ["review-game/references/evidence.md differs from design-game/references/evidence.md"],
    ),
}


class CheckTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        shutil.copytree(ROOT / "skills", self.root / "skills")
        shutil.copytree(ROOT / "evals", self.root / "evals")
        shutil.copytree(ROOT / "samples", self.root / "samples", ignore=shutil.ignore_patterns("build"))
        (self.root / "scripts").mkdir()
        shutil.copy(ROOT / "scripts/eval_tasks.py", self.root / "scripts/eval_tasks.py")
        for file in (*ROOT.glob("*.md"), ROOT / "skills.sh.json"):
            shutil.copy(file, self.root / file.name)

    def replace(self, file, old, new):
        path = self.root / file
        text = path.read_text()
        self.assertIn(old, text)
        path.write_text(text.replace(old, new))

    def test_this_repository_passes(self):
        self.assertEqual(check(ROOT), [])

    def test_each_break_is_the_one_problem_found(self):
        for case, (file, old, new, problems) in EDITS.items():
            with self.subTest(case):
                original = (self.root / file).read_text()
                self.replace(file, old, new)
                found = check(self.root)
                (self.root / file).write_text(original)
                self.assertEqual(found, problems)

    def add_skill(self, name, body):
        """A skill outside the families of method skills, in every list that has to name it."""
        folder = self.root / "skills" / name
        folder.mkdir()
        frontmatter = f"---\nname: {name}\ndescription: Facts.\nlicense: MIT\n---\n"
        (folder / "SKILL.md").write_text(frontmatter + body)
        self.replace("skills.sh.json", '"review-game"]', f'"review-game", "{name}"]')
        triggers = self.root / "evals/triggers.json"
        cases = [*json.loads(triggers.read_text()), {"request": "facts?", "skill": name}]
        triggers.write_text(json.dumps(cases))
        readme = self.root / "README.md"
        text = readme.read_text()
        end = text.index("\n", text.index("(skills/review-game/SKILL.md)"))
        row = f"\n| [{name}](skills/{name}/SKILL.md) | | |"
        readme.write_text(text[:end] + row + text[end:])

    def test_a_knowledge_skill_says_what_it_was_verified_on(self):
        self.add_skill("some-engine", "# Some engine\n\n**Verified on:** version 4\n\n**Versions move.** Look.\n[More](more.md)\n")
        more = self.root / "skills/some-engine/more.md"
        more.write_text("# More\n\n**Verified on:** version 4, a phone\n")
        self.assertEqual(check(self.root), [])
        more.write_text("# More\n\nIt was **Verified on:** version 4.\n")
        self.assertEqual(
            check(self.root),
            ["some-engine: more.md has no line that starts with '**Verified on:**'"],
        )
        more.write_text("# More\n\n**Verified on:** version 4\n")
        self.replace("skills/some-engine/SKILL.md", "**Versions move.** Look.", "")
        self.assertEqual(
            check(self.root), ["some-engine: SKILL.md has no paragraph that starts with '**Versions move.**'"]
        )

    def test_code_that_no_sample_file_checks(self):
        page = "skills/plan-change/references/cases.md"
        original = (self.root / page).read_text()
        (self.root / page).write_text(original + "\n- In a list:\n\n  ```csharp\n  int a;\n  ```\n")
        self.assertEqual(
            check(self.root), ["no file in samples/ checks the csharp of plan-change/references/cases.md"]
        )
        file = self.root / "samples/unity/Assets/More.cs"
        file.write_text("//@ plan-change/references/cases.md csharp\n")
        self.assertEqual(check(self.root), [])
        (self.root / page).write_text(original)
        self.assertEqual(
            check(self.root), ["samples/ asks for csharp of plan-change/references/cases.md, which has none"]
        )

    def test_description_length(self):
        path = self.root / PLAN
        lines = path.read_text().splitlines(keepends=True)
        for length, problems in {
            0: ["plan-change: description has 0 characters, not 1-1024"],
            1024: [],
            1025: ["plan-change: description has 1025 characters, not 1-1024"],
        }.items():
            with self.subTest(length):
                lines[2] = f"description: {'x' * length}\n"
                path.write_text("".join(lines))
                self.assertEqual(check(self.root), problems)

    def test_skill_length(self):
        path = self.root / PLAN
        original = path.read_text()
        for length, problems in {
            499: [],
            500: ["plan-change: SKILL.md has 500 lines, not under 500"],
        }.items():
            with self.subTest(length):
                path.write_text(original + "\n" * (length - len(original.splitlines())))
                self.assertEqual(check(self.root), problems)

    def test_a_quoted_description_may_hold_a_colon(self):
        self.replace(PLAN, "description: Design", "description: 'Now: design")
        self.assertEqual(check(self.root), [])

    def test_names(self):
        for name, valid in {
            "a1-b2": True, "x" * 64: True, "x" * 65: False, "Plan": False,
            "-plan": False, "plan-": False, "plan--change": False, "plan_change": False,
        }.items():
            with self.subTest(name):
                fields = {"name": name, "description": "x", "license": "MIT"}
                problem = f"name {name!r} isn't 1-64 lowercase words joined by hyphens"
                self.assertEqual(check_frontmatter(name, fields), [] if valid else [problem])

    def test_a_missing_template(self):
        (self.root / TEMPLATE).unlink()
        self.replace(
            "skills/setup-workflow-profile/SKILL.md",
            "[assets/workflow-profile.md](assets/workflow-profile.md)",
            "the template",
        )
        self.assertEqual(
            check(self.root), ["setup-workflow-profile: assets/workflow-profile.md is missing"]
        )

    def test_a_missing_design_profile(self):
        (self.root / GAME_TEMPLATE).unlink()
        self.replace(
            "skills/design-game/SKILL.md",
            "[assets/design-profile.md](assets/design-profile.md)",
            "the template",
        )
        self.assertEqual(check(self.root), ["design-game: assets/design-profile.md is missing"])

    def test_the_command_fails_only_on_a_problem(self):
        command = [sys.executable, ROOT / "scripts" / "check.py", self.root]
        passed = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual((passed.returncode, passed.stdout), (0, "All skills pass.\n"))
        self.replace(PLAN, "license: MIT", "license: MIT\nversion: 1")
        failed = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(failed.returncode, 1)
        self.assertEqual(failed.stdout.splitlines()[-1], "1 problems")

    def test_a_hidden_file_is_ignored(self):
        (self.root / "skills/plan-change/.DS_Store").write_text("")
        self.assertEqual(check(self.root), [])

    def test_a_folder_without_a_skill(self):
        (self.root / "skills/notes").mkdir()
        problems = check(self.root)
        self.assertEqual(problems[0], "notes: has no SKILL.md with frontmatter")

    def test_nested_metadata(self):
        self.replace(PLAN, "license: MIT", 'license: MIT\nmetadata:\n  author: "someone"')
        self.assertEqual(check(self.root), [])

    def test_a_binary_file(self):
        (self.root / "skills/plan-change/picture.png").write_bytes(b"\x89PNG\xff\xfe")
        self.assertEqual(check(self.root), ["plan-change: SKILL.md doesn't link to picture.png"])

    def test_triggers_without_a_request_for_no_skill(self):
        triggers = self.root / "evals/triggers.json"
        cases = [case for case in json.loads(triggers.read_text()) if case["skill"]]
        triggers.write_text(json.dumps(cases))
        self.assertEqual(check(self.root), ["evals/triggers.json has no request that should load no skill"])

    def test_a_file_that_only_a_reference_links_to(self):
        (self.root / "skills/plan-change/references/deep.md").write_text("# Deep\n")
        with (self.root / "skills/plan-change/references/cases.md").open("a") as cases:
            cases.write("See [more](deep.md).\n")
        self.assertEqual(
            check(self.root), ["plan-change: SKILL.md doesn't link to references/deep.md"]
        )

    def test_a_bundled_file_nothing_links_to(self):
        (self.root / "skills/plan-change/references/extra.md").write_text("# Extra\n")
        self.assertEqual(
            check(self.root), ["plan-change: SKILL.md doesn't link to references/extra.md"]
        )


if __name__ == "__main__":
    unittest.main()
