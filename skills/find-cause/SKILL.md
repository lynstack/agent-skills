---
name: find-cause
description: Find why something is wrong before fixing it, in any language or kind of software. Use this for a bug, a crash, an error or stack trace, a failing or flaky test, a red CI job, a slowdown, or anything that "doesn't work", "works on my machine" or behaves strangely, even when the user only says "fix it" or asks why. Covers reproducing, finding the cause by evidence, the same cause elsewhere, and telling a fix from a patch.
license: MIT
---

# Finding the cause

A fix made before the cause is known comes back. Name the cause, prove it, then fix it everywhere it
occurs. If the error itself names the cause (a typo, a missing import), fix it, look for the same
slip elsewhere, and skip the rest.

<!-- shared:learn -->

The project's agent guide (`AGENTS.md`, `CLAUDE.md`, …) wins over this skill. Its **Workflow
profile** section, if it has one, states the project's facts by entry. When a step needs an entry
that is missing, and only then, infer it from the CI config, the task runner and `git log`.
<!-- /shared:learn -->

Profile entries used here: **Reproducing**, **Shared mechanisms**, **Ask first**, **Checks**.

## 1. Get one command that shows the bug

Find a command that fails on this very symptom, in seconds, the same way every time: a test at the
lowest layer that shows it, with the smallest input that still fails. **Reproducing** names the
layers and where the logs are. Every later step uses this command.

- **Flaky**: raise the failure rate (its seed and order, a loop, load, a held lock) until you can
  work with it. Never rerun until green.
- **Only in CI, in the built product or on another machine**: read the failed job's log, then
  compare versions, build settings, cache, environment, OS, time zone, parallelism, files never
  committed.
- **Only in production or on a device**: observe, don't experiment. Find the order of events and
  replay it in a test.
- **Slow**: measure and profile at a stated size before believing any theory.
- **It deletes, sends or charges**: reproduce on a copy or a fake.

If you can't reproduce it, don't fix it by reading alone: report what you tried and what would show
it next time.

## 2. Find the cause by evidence

- Read the whole error, then the whole path: the function that decides, its guards, its callers.
  Follow the value hop by hop from where it is made to where it shows wrong.
- Test one hypothesis at a time, the likeliest first, with an observation that could refute it.
  Don't try fixes to see whether the symptom goes away.
- For a regression, `git bisect run` with your command, in a separate worktree. If it came with an
  upgrade, or with no change of yours, compare the versions that were installed, then read the changelog
  between them for what was deprecated, removed or given another default.
- **A failing check may be what is out of date.** If it fails on the base version too, your change
  isn't the cause. Name the rule it assumes and test that rule alone at the lowest layer. Update the
  check only when the rule was changed on purpose, and keep it as strict; otherwise fix the code.
- Print no secret, and remove every temporary print.

The cause is named when you can say which input triggers it, which line decides wrong, and why that
line's assumption fails.

## 3. Fix it once, everywhere

If the user asked only why, report and stop.

1. **Search for the same cause**: the same pattern, the function's other callers, its siblings and
   copies. Fix them all, or name those you leave.
2. Turn the reproduction into a test and see it fail. If a test should have caught the bug, find why
   it didn't and fix that test too.
3. Fix the line that decides wrong, even when a workaround at the symptom is smaller. Code that went
   around one of the **Shared mechanisms** goes through it. Propose, don't make, what is on the
   **Ask first** list; with none, a change to stored data or a public interface.
4. Run the reproduction and the project's **Checks**.

It is a patch, not a fix, when it special-cases one input, adds a sleep or a retry, swallows an
error, loosens a check, or works around a callee that is wrong. When users are hurting now, propose
stopping the damage first (a revert, a flag), then keep looking.

## Stop and report

Stop after three refuted hypotheses with no new lead, or when the fix is the user's decision or lies
in a dependency. Give each hypothesis and what refuted it, and call a likely cause likely.

Otherwise report the cause in a sentence or two that someone who saw only the symptom can follow,
how you reproduced it, the fix, and the other places. The commit body carries the first two.
