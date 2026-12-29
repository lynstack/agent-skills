#!/usr/bin/env python3
"""Check what the Agent Skills spec and this repository require of every skill.

Usage: python3 scripts/check.py [repository root]

Prints each problem and exits 1 when there is any. Needs only Python's standard library.
"""

from __future__ import annotations

import json
import re
import sys
import textwrap
from pathlib import Path

NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MAX_NAME = 64
MAX_DESCRIPTION = 1024
MAX_LINES = 500

# Method skills come in families: each shares an introduction and reads a profile that one of them, the
# writer, holds as a template. Every other skill holds knowledge of a technology (check_knowledge), so
# a new one of those needs no change here.
SETUP = "setup-workflow-profile"
FAMILIES = {
    SETUP: (
        "assets/workflow-profile.md",
        {SETUP, "plan-change", "prove-tests", "find-cause", "finish-change"},
    ),
    "design-game": ("assets/design-profile.md", {"design-game", "review-game"}),
}

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"^```.*?^```", re.M | re.S)
SHARED = re.compile(r"<!-- shared:(learn|play) -->\n(.*?)<!-- /shared:\1 -->", re.S)
HYPHENATED = re.compile(r"`([a-z]+(?:-[a-z]+)+)`")
ENTRIES_USED = re.compile(r"Profile entries used here: (.*?)\.(?:\s|$)", re.S)
REMINDER = re.compile(r"Load the `plan-change` skill .*? review\.")
REMINDER_FILES = ("README.md", f"skills/{SETUP}/SKILL.md", "scripts/eval_tasks.py")
ENTRY_MENTIONED = re.compile(r"profile's\s+\*\*([^*]+)\*\*")
ENTRY_DEFINED = re.compile(r"^- \*\*([^*]+)\*\*:", re.M)
BOLD = re.compile(r"\*\*([^*]+)\*\*")
# a line in samples/ that stands for the code of a page in one language, and the languages that need one
SAMPLES_OF = re.compile(r"^//@ (\S+) (\w+)\n", re.M)
COMPILED = ("csharp", "hlsl", "objc", "java")
# how SKILL.md of a knowledge skill tells an agent what to do when its versions are newer
MOVES = "**Versions move.** "
VERIFIED = re.compile(r"^\*\*Verified on:\*\* \S", re.M)
# What must never be published: a home folder, a key, or an ad account other than Google's for tests.
PRIVATE = re.compile(
    r"/(?:Users|home)/\w+|\b[0-9a-fA-F]{32,}\b|\bAIza[\w-]{30,}|\bgh[opsu]_\w{30,}"
    r"|ca-app-pub-(?!3940256099942544)\d+"
)


def names_in(pattern: re.Pattern, text: str) -> set[str]:
    """The names a pattern finds, each on one line however the text wraps."""
    return {" ".join(name.split()) for name in pattern.findall(text)}


def anchors_in(text: str) -> set[str]:
    """What a link can point to: each heading as GitHub writes it in an address."""
    headings = re.findall(r"^#+ (.+)$", FENCE.sub("", text), re.M)
    return {re.sub(r"[^\w\- ]", "", heading.lower()).strip().replace(" ", "-") for heading in headings}


def read_frontmatter(text: str) -> tuple[dict[str, str], str] | None:
    """The top-level fields and the body, or None when the frontmatter is missing or unclosed."""
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if match is None:
        return None
    fields = {}
    for line in match[1].splitlines():
        field = re.match(r"([A-Za-z][\w-]*):\s*(.*)", line)
        if field:
            fields[field[1]] = field[2].strip()
    return fields, match[2]


def check_frontmatter(folder: str, fields: dict[str, str]) -> list[str]:
    problems = []
    name = fields.get("name", "")
    if name != folder:
        problems.append(f"name is {name!r}, not its folder's")
    if not NAME.fullmatch(name) or len(name) > MAX_NAME:
        problems.append(f"name {name!r} isn't 1-{MAX_NAME} lowercase words joined by hyphens")
    description = fields.get("description", "")
    if not 1 <= len(description) <= MAX_DESCRIPTION:
        problems.append(f"description has {len(description)} characters, not 1-{MAX_DESCRIPTION}")
    if description[:1] in (">", "|"):
        problems.append("description is a block: write it on one line, so its length is checked")
    if re.search(r":\s", description) and description[:1] not in "\"'":
        problems.append("description holds ': ' unquoted, which is invalid YAML")
    if "license" not in fields:
        problems.append("license is missing: a skill is installed without the repository's LICENSE")
    for unknown in sorted(fields.keys() - FIELDS):
        problems.append(f"{unknown!r} isn't a field of the specification")
    return problems


def check_files(skill: Path, body: str) -> list[str]:
    """Links resolve inside the skill, and SKILL.md links to each bundled file."""
    problems = []
    linked = set()
    for document in sorted(skill.rglob("*.md")):
        text = body if document.name == "SKILL.md" else document.read_text()
        for target in LINK.findall(FENCE.sub("", text)):
            if re.match(r"[a-z]+:", target):
                continue
            address, _, anchor = target.partition("#")
            path = (document.parent / address).resolve() if address else document.resolve()
            if not path.is_relative_to(skill.resolve()):
                problems.append(f"{document.name} links outside the skill: {target}")
            elif not path.is_file():
                problems.append(f"{document.name} links to a missing file: {target}")
            elif anchor and anchor not in anchors_in(path.read_text()):
                problems.append(f"{document.name} links to a missing heading: {target}")
            if document.name == "SKILL.md":
                linked.add(path)
    for file in sorted(skill.rglob("*")):
        hidden = file.name.startswith(".")
        if file.is_file() and file.name != "SKILL.md" and not hidden and file.resolve() not in linked:
            problems.append(f"SKILL.md doesn't link to {file.relative_to(skill)}")
    return problems


def check_skill_names(root: Path, names: set[str]) -> list[str]:
    """Every `hyphenated-name` in backticks, and every skill an eval expects, is a skill here."""
    documents = sorted([*root.glob("*.md"), *(root / "skills").rglob("*.md")])
    problems = [
        f"{document.relative_to(root)} names `{name}`, which isn't a skill here"
        for document in documents
        for name in sorted(set(HYPHENATED.findall(document.read_text())) - names)
    ]
    cases = json.loads((root / "evals" / "triggers.json").read_text())
    if all(case["skill"] for case in cases):
        problems.append("evals/triggers.json has no request that should load no skill")
    expected = {case["skill"] for case in cases} - {None}
    if expected != names:
        problems.append(f"evals/triggers.json expects {sorted(expected)}, not {sorted(names)}")
    return problems


def check_profile(bodies: dict[str, str], template: str, writer: str) -> list[str]:
    """The skills read the same introduction, and only entries that the writer's template defines."""
    problems = []
    defined = names_in(ENTRY_DEFINED, template)
    used = set()
    shared = {}
    for name, body in bodies.items():
        # an entry is used by its name in bold, or by "the profile's" and any name
        outside = ENTRIES_USED.sub("", body)
        mentioned = names_in(ENTRY_MENTIONED, outside) | (names_in(BOLD, outside) & defined)
        if name != SETUP:
            block = SHARED.search(body)
            listed = ENTRIES_USED.search(body)
            if block is None or listed is None:
                problems.append(f"{name}: has no shared introduction or no list of profile entries")
                continue
            shared[name] = block[2]
            entries = names_in(BOLD, listed[1])
            for entry in sorted(mentioned - entries):
                problems.append(f"{name}: uses the entry {entry!r} without listing it")
            for entry in sorted((entries & defined) - mentioned):
                problems.append(f"{name}: lists the entry {entry!r} but no step uses it")
            mentioned |= entries
        for entry in sorted(mentioned - defined):
            problems.append(f"{name}: the template defines no entry {entry!r}")
        used |= mentioned
    for entry in sorted(defined - used):
        problems.append(f"{writer}: no skill reads the entry {entry!r}")
    if len(set(shared.values())) > 1:
        problems.append(f"the shared introduction differs between {', '.join(sorted(shared))}")
    return problems


def check_knowledge(skill: Path) -> list[str]:
    """What a technology does changes with its version, so each document says what it was seen on, and the
    skill what to do when the project is ahead of it."""
    behind = [] if MOVES in (skill / "SKILL.md").read_text() else [f"SKILL.md has no paragraph that starts with '{MOVES.strip()}'"]
    return behind + [
        f"{document.relative_to(skill)} has no line that starts with '**Verified on:**'"
        for document in sorted(skill.rglob("*.md"))
        if not VERIFIED.search(document.read_text())
    ]


def check_private(root: Path) -> list[str]:
    """The skills are public. This finds the plain slips; names of projects need a reader."""
    return [
        f"{file.relative_to(root)} holds what looks private: {found[0]}"
        for file in sorted([*root.glob("*.md"), *(root / "skills").rglob("*")])
        if file.is_file() and not file.name.startswith(".")
        for found in PRIVATE.finditer(file.read_text(errors="ignore"))
    ]


def check_copies(root: Path) -> list[str]:
    """A reference that several skills hold, as each is installed alone, is the same in all of them."""
    first: dict[str, Path] = {}
    problems = []
    for file in sorted((root / "skills").glob("*/references/*.md")):
        original = first.setdefault(file.name, file)
        if file.read_text() != original.read_text():
            skills = root / "skills"
            problems.append(f"{file.relative_to(skills)} differs from {original.relative_to(skills)}")
    return problems


def check_lists(root: Path, names: set[str]) -> list[str]:
    """skills.sh.json groups each skill once, and the README lists each group under its own heading."""
    problems = []
    config = json.loads((root / "skills.sh.json").read_text())
    groups = {group["title"]: group["skills"] for group in config["groupings"]}
    grouped = [name for group in config["groupings"] for name in group["skills"]]
    if sorted(grouped) != sorted(names):
        problems.append(f"skills.sh.json groups {sorted(grouped)}, not {sorted(names)}")
    listed = {}
    for section in re.split(r"^## ", (root / "README.md").read_text(), flags=re.M):
        rows = re.findall(r"\[([^\]]+)\]\(skills/([^/)]+)/SKILL\.md\)", section)
        if rows:
            listed[section.splitlines()[0]] = [
                text if text == target else f"{text} -> {target}" for text, target in rows
            ]
    for title in [*groups, *(listed.keys() - groups.keys())]:
        if listed.get(title, []) != groups.get(title, []):
            problems.append(
                f"README.md lists {listed.get(title, [])} under {title!r}, not {groups.get(title, [])}"
            )
    return problems


def check_reminder(root: Path) -> list[str]:
    """The line that tells an agent to load the skills is the same wherever it is written."""
    found = {}
    for file in REMINDER_FILES:
        text = re.sub(r"\s*\n[ >]*", " ", (root / file).read_text())
        match = REMINDER.search(text)
        if match is None:
            return [f"{file} has no line that tells an agent to load the skills"]
        found[file] = match[0]
    if len(set(found.values())) > 1:
        return [f"the line that tells an agent to load the skills differs between {', '.join(found)}"]
    return []


def samples(page: Path, language: str) -> list[str]:
    """The blocks of code in that language on a page, without the indent of a list."""
    blocks = re.findall(rf"^ *```{language}\n(.*?)^ *```", page.read_text(), re.M | re.S)
    return [textwrap.dedent(block) for block in blocks]


def sample_files(root: Path) -> list[Path]:
    """The files of samples/, without what a run of check_samples.py made."""
    folder = root / "samples"
    files = [file for file in folder.rglob("*") if file.is_file() and file.name != ".DS_Store"]
    return [file for file in files if file.relative_to(folder).parts[0] != "build"]


def check_samples(root: Path) -> list[str]:
    """Each page with code to compile is asked for by a file that check_samples.py compiles."""
    wanted = set()
    for file in sample_files(root):
        wanted |= set(SAMPLES_OF.findall(file.read_text())) if file.suffix != ".md" else set()
    there = {
        (page.relative_to(root / "skills").as_posix(), language)
        for page in (root / "skills").rglob("*.md")
        for language in COMPILED
        if samples(page, language)
    }
    return [f"no file in samples/ checks the {language} of {page}" for page, language in sorted(there - wanted)] + [
        f"samples/ asks for {language} of {page}, which has none" for page, language in sorted(wanted - there)
    ]


def check(root: Path) -> list[str]:
    folders = sorted(path for path in (root / "skills").iterdir() if path.is_dir())
    names = {folder.name for folder in folders}
    problems = []
    bodies = {}
    for folder in folders:
        file = folder / "SKILL.md"
        parsed = read_frontmatter(file.read_text()) if file.is_file() else None
        if parsed is None:
            problems.append(f"{folder.name}: has no SKILL.md with frontmatter")
            continue
        fields, bodies[folder.name] = parsed
        found = check_frontmatter(folder.name, fields)
        lines = len(file.read_text().splitlines())
        if lines >= MAX_LINES:
            found.append(f"SKILL.md has {lines} lines, not under {MAX_LINES}")
        found += check_files(folder, bodies[folder.name])
        problems += [f"{folder.name}: {problem}" for problem in found]
    for writer, (template, members) in FAMILIES.items():
        family = {name: body for name, body in bodies.items() if name in members}
        file = root / "skills" / writer / template
        if file.is_file():
            problems += check_profile(family, file.read_text(), writer)
        else:
            problems.append(f"{writer}: {template} is missing")
    methods = set().union(*(members for _, members in FAMILIES.values()))
    for name in sorted(bodies.keys() - methods):
        problems += [f"{name}: {found}" for found in check_knowledge(root / "skills" / name)]
    problems += check_private(root)
    problems += check_copies(root) + check_skill_names(root, names) + check_lists(root, names)
    return problems + check_samples(root) + check_reminder(root)


if __name__ == "__main__":
    repository = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    found = check(repository)
    for problem in found:
        print(problem)
    print(f"{len(found)} problems" if found else "All skills pass.")
    sys.exit(1 if found else 0)
