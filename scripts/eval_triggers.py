#!/usr/bin/env python3
"""Check that an agent picks the right skill for each request in evals/triggers.json.

Usage: python3 scripts/eval_triggers.py [--model MODEL] [--runs N] [--only TEXT]

Runs the `claude` command once per request and run, on your own account, in a copy of
evals/project with this repository's skills and none of yours. A run ends at the first of
them that it loads, and it may read files but not change them. Exits 1 when a request picks another
skill in half its runs or more.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TIMEOUT_SECONDS = 180
PARALLEL_RUNS = 5


def first_skill(lines) -> str | None:
    """The first of our skills loaded in a stream of `claude` events, or None when it ends without one.

    Claude Code has skills of its own, such as `run`, and those are neither right nor wrong here.
    """
    ours = {folder.name for folder in (ROOT / "skills").iterdir()}
    for line in lines:
        event = json.loads(line)
        if event.get("type") == "result" and event.get("is_error"):
            raise RuntimeError(f"claude failed: {event.get('result') or event.get('subtype')}")
        if event.get("type") != "assistant":
            continue
        for block in event["message"]["content"]:
            if block.get("type") != "tool_use" or block["name"] != "Skill":
                continue
            if block["input"]["skill"] in ours:
                return block["input"]["skill"]
    return None


def make_project(folder: Path) -> None:
    """A Git repository that has what the requests speak of, with the skills committed and a change that isn't."""
    shutil.copytree(ROOT / "evals" / "project", folder, dirs_exist_ok=True)
    shutil.copytree(ROOT / "skills", folder / ".claude" / "skills")
    identity = ["-c", "user.name=Eval", "-c", "user.email=eval@example.com"]
    for arguments in (["init"], ["add", "."], [*identity, "commit", "-m", "Add the shop"]):
        subprocess.run(["git", *arguments], cwd=folder, check=True, capture_output=True)
    prices = folder / "prices.py"
    prices.write_text("def total(prices, discount=0):\n    return sum(prices) - discount\n")


def outcome(request: str, model: str | None) -> str | None:
    """What `picked` gives, or the error as text, so that one failed run leaves the others' results."""
    try:
        return picked(request, model)
    except Exception as error:
        return f"error: {error}"


def picked(request: str, model: str | None) -> str | None:
    with tempfile.TemporaryDirectory() as folder:
        make_project(Path(folder))
        command = ["claude", "-p", request, "--output-format", "stream-json", "--verbose"]
        command += ["--setting-sources", "project", "--strict-mcp-config"]
        command += ["--no-session-persistence", "--permission-mode", "manual"]
        command += ["--model", model] if model else []
        errors = tempfile.TemporaryFile("w+")
        process = subprocess.Popen(
            command,
            cwd=folder,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=errors,
            text=True,
        )
        timer = threading.Timer(TIMEOUT_SECONDS, process.kill)
        timer.start()
        try:
            skill = first_skill(process.stdout)
            if skill is None and process.wait() != 0:
                errors.seek(0)
                raise RuntimeError(f"claude exited with {process.returncode}: {errors.read()}")
            return skill
        finally:
            timer.cancel()
            process.kill()
            process.wait()
            errors.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--model", help="the model to run, the account's default when left out")
    parser.add_argument("--runs", type=int, default=1, help="runs for each request (default 1)")
    parser.add_argument("--only", default="", help="only the requests that contain this text")
    options = parser.parse_args()

    cases = json.loads((ROOT / "evals" / "triggers.json").read_text())
    cases = [case for case in cases if options.only in case["request"]]
    with ThreadPoolExecutor(PARALLEL_RUNS) as pool:
        runs = [
            [pool.submit(outcome, case["request"], options.model) for _ in range(options.runs)]
            for case in cases
        ]
        failed = 0
        for case, futures in zip(cases, runs):
            skills = [future.result() for future in futures]
            passed = skills.count(case["skill"]) * 2 > len(skills)
            failed += not passed
            print(f"{'ok  ' if passed else 'FAIL'} {case['skill']} <- {case['request']}")
            if not passed:
                print(f"     picked {skills}")
    print(f"{len(cases) - failed} of {len(cases)} requests picked the right skill.")
    return 1 if failed or not cases else 0


if __name__ == "__main__":
    sys.exit(main())
