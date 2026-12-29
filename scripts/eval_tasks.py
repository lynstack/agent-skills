#!/usr/bin/env python3
"""Measure what the skills change: the result, the cost and the time of small real tasks.

Usage: python3 scripts/eval_tasks.py --models sonnet,opus [--skills none,skills] [--runs N]
                                     [--only TASK,...] [--how found|guide|named] [--log FILE]

Runs the `claude` command on your own account, in a copy of each repository in evals/tasks, with the
skills of each folder in --skills, or none. Then evals/grade.py checks what it left. The agent may
edit and run code in that copy, without asking.
"""

from __future__ import annotations

import argparse
import json
import shutil
import statistics
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "evals" / "tasks"
sys.path.insert(0, str(ROOT / "evals"))

from grade import CHECKS, grade  # noqa: E402

# what --how guide puts in the project's agent guide
GUIDE = """Load the `plan-change` skill before you add or change a feature, `find-cause` before you fix
a bug, `prove-tests` before you write tests, and `finish-change` before you commit or review.
"""
# the skill that --how named asks for
SKILL_FOR = {
    "readme-typo": "finish-change",
    "invite-limit": "plan-change",
    "shipping-tests": "prove-tests",
    "leave-team": "plan-change",
    "expiring-invites": "plan-change",
    "review-branch": "finish-change",
}
TIMEOUT_SECONDS = 420
PARALLEL_RUNS = 10
MAX_DOLLARS = "3"
COMMANDS = (
    "awk cat cd cp diff echo find git go gofmt grep head ls mkdir mktemp mv node nl printf pwd "
    "python3 rg rm sed sort tail test touch tr true wc xargs"
)


def make_repository(task: str, skills: str, folder: Path) -> None:
    shutil.copytree(TASKS / task / "repo", folder)
    identity = ["-c", "user.name=Eval", "-c", "user.email=eval@example.com"]
    for arguments in (["init", "-b", "main"], ["add", "."], [*identity, "commit", "-m", "Start"]):
        subprocess.run(["git", *arguments], cwd=folder, check=True, capture_output=True)
    for key, value in (("user.name", "Eval"), ("user.email", "eval@example.com")):
        subprocess.run(["git", "config", key, value], cwd=folder, check=True)
    if (TASKS / task / "change").is_dir():
        subprocess.run(["git", "switch", "-c", "change"], cwd=folder, check=True, capture_output=True)
        shutil.copytree(TASKS / task / "change", folder, dirs_exist_ok=True)
        subprocess.run(["git", "commit", "-am", "Change"], cwd=folder, check=True, capture_output=True)
    (folder / ".git" / "info" / "exclude").write_text(".claude\nCLAUDE.md\n__pycache__\n")
    if skills != "none":
        shutil.copytree(ROOT / skills, folder / ".claude" / "skills")


def measure(task: str, model: str, skills: str, how: str = "found") -> dict:
    with tempfile.TemporaryDirectory() as parent:
        folder = Path(parent) / task
        make_repository(task, skills, folder)
        request = (TASKS / task / "prompt.txt").read_text()
        if how == "guide" and skills != "none":
            (folder / "CLAUDE.md").write_text(GUIDE)
        if how == "named" and skills != "none":
            request = f"Use the {SKILL_FOR[task]} skill. {request}"
        command = ["claude", "-p", request]
        command += ["--model", model, "--output-format", "stream-json", "--verbose"]
        command += ["--setting-sources", "project", "--strict-mcp-config"]
        command += ["--no-session-persistence", "--permission-mode", "acceptEdits"]
        command += ["--max-budget-usd", MAX_DOLLARS, "--allowedTools"]
        command += ["Read", "Edit", "Write", "Skill", "Agent"]
        command += [f"Bash({name}:*)" for name in COMMANDS.split()]
        row = {"task": task, "model": model, "skills": skills}
        try:
            done = subprocess.run(
                command,
                cwd=folder,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                timeout=TIMEOUT_SECONDS,
            )
            events = [json.loads(line) for line in done.stdout.splitlines()]
            result = next(event for event in events if event["type"] == "result")
        except (subprocess.TimeoutExpired, StopIteration, ValueError) as error:
            return {**row, "error": type(error).__name__}
        if result["is_error"]:
            return {**row, "error": result.get("result") or result["subtype"]}
        uses = [
            block
            for event in events
            if event["type"] == "assistant"
            for block in event["message"]["content"]
            if block["type"] == "tool_use"
        ]
        return {
            **row,
            "failed": grade(task, folder, result["result"]),
            "dollars": result["total_cost_usd"],
            "seconds": result["duration_ms"] / 1000,
            "turns": result["num_turns"],
            "loaded": [use["input"].get("skill") for use in uses if use["name"] == "Skill"],
            "agents": sum(use["name"] in ("Agent", "Task") for use in uses),
            "answer": result["result"],
        }


def summarize(rows: list[dict]) -> list[str]:
    """A table with a line for each model and set of skills, means over all their runs."""
    lines = ["model    skills        checks met   cost  time  turns"]
    groups = {}
    for row in rows:
        groups.setdefault((row["model"], row["skills"]), []).append(row)
    for (model, skills), group in groups.items():
        done = [row for row in group if "error" not in row]
        total = sum(len(CHECKS[row["task"]]) for row in group)
        met = sum(len(CHECKS[row["task"]]) - len(row["failed"]) for row in done)
        line = f"{model:8} {Path(skills).name:12} {met:>4} of {total:<4}"
        if done:
            means = [statistics.mean(row[key] for row in done) for key in ("dollars", "seconds", "turns")]
            line += f" ${means[0]:5.2f} {means[1]:4.0f}s {means[2]:5.1f}"
        if len(done) < len(group):
            line += f"  {len(group) - len(done)} runs failed"
        lines.append(line)
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--models", required=True)
    parser.add_argument("--skills", default="none,skills")
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--only", default=",".join(CHECKS))
    parser.add_argument("--how",
        choices=("found", "guide", "named"),
        default="found",
        help="whether the agent finds the skills by itself (default), or is told of them in the "
        "agent guide or in each request",
    )
    parser.add_argument("--log", type=Path, help="append each run to this file, as JSON lines")
    options = parser.parse_args()

    jobs = list(
        product(
            options.only.split(","),
            options.models.split(","),
            options.skills.split(","),
            range(options.runs),
        )
    )
    rows = []
    with ThreadPoolExecutor(PARALLEL_RUNS) as pool:
        for done in as_completed([pool.submit(measure, *job[:3], options.how) for job in jobs]):
            row = done.result()
            rows.append(row)
            problem = row.get("error") or "; ".join(row["failed"]) or "all checks met"
            name = Path(row["skills"]).name
            print(f"{row['model']:8} {name:12} {row['task']:14} {problem}", flush=True)
            if options.log:
                with options.log.open("a") as log:
                    log.write(json.dumps(row) + "\n")
    rows.sort(key=lambda row: (row["model"], row["skills"]))
    print("\n".join(summarize(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
