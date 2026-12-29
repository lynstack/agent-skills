---
name: finish-change
description: Take a change from "it works" to done, in any language or kind of software. Use this before a commit, before saying that a change is finished, fixed or ready, and when asked to commit, wrap up, double-check or review changes before a merge. Covers the project's checks, what the diff made untrue elsewhere, when a fresh review pays, the commit message and an honest report.
license: MIT
---

# Finishing a change

What slips through is rarely in the changed lines: it is the doc, the caller or the copy that they
made untrue.

**Keep it in proportion.** A typo needs only a look at the diff, then step 4. Do these steps in one
pass, with commands batched, and don't repeat what you already did in this task.

**Asked only to review or double-check?** Edit and commit nothing. Do steps 1 to 3, then report each
finding, the worst first: where it is, what goes wrong, and how you know.

<!-- shared:learn -->

The project's agent guide (`AGENTS.md`, `CLAUDE.md`, …) wins over this skill. Its **Workflow
profile** section, if it has one, states the project's facts by entry. When a step needs an entry
that is missing, and only then, infer it from the CI config, the task runner and `git log`.
<!-- /shared:learn -->

Profile entries used here: **Checks**, **Seeing it**, **Risky changes**, **Commits**.

## 1. Check it

- Run the **Checks** that cover what changed, each after the last edit that could change its result,
  and read the output: zero tests run is not a pass. Fix a failure at its cause; never disable a
  check or weaken a test to get past it.
- Read the warnings too. A deprecated call that the diff adds is replaced now, unless the oldest
  version the project supports has only that one: then say so. One that was there before goes in the
  report, and no warning is switched off to hide it.
- New behavior has a test that you saw fail without it. A change meant to keep behavior (a
  refactoring, a rename) gives the same results before and after, on inputs that reach what it
  moved.
- If a person will see or use the result, look at it as they would, in the build they get where that
  differs from the development view (**Seeing it**). If you can't, say so.

## 2. Read the whole diff as a reviewer

Read `git status` and `git diff HEAD`, new files too. Commits already on the branch aren't in that
diff: add `git diff <base>...HEAD`, with the branch it will merge into as the base.

- **Ripples**: search the whole project, docs and config included, for every name, value and rule
  the change touched, in each form it can take (`10 MB`, `10485760`, "ten megabytes"; the sentence
  that says there is no limit). Fix what is now untrue. This is the step most often skipped.
- **Scope**: all that was asked and nothing else; no debug output, stray file or reformatting.
- **Names**: a caller who reads only the name and signature assumes nothing false. After a bulk
  rename, read each new name against the body it names: a wrong one compiles and passes, and one old
  name may have named different things.
- **Safe to share**: no secret, personal data or private path.
- **Cause, not symptom**: no special case, sleep or swallowed error where a shared cause should be
  fixed.
- **Changelog**, if the project keeps one and a user would notice the change.

## 3. Get a fresh review only where it pays

That is when a mistake would leak or lose data, lose money or be hard to undo (permissions, secrets,
stored data, a released interface), when the change is on the **Risky changes** list, or when the
user asks. Give one subagent or new session
[references/reviewer-brief.md](references/reviewer-brief.md) filled in, without your conclusions.
Check each finding, fix it by its cause, or say why not. Review again only if the fixes are
themselves risky.

## 4. Commit and report

Commit if the user or the guide asks for it; otherwise offer the message. Pushing, publishing and
deploying each need their own request. Stage this change's files by name, one logical change for
each commit, in the form of **Commits** or recent `git log`. The body says why, and what the diff
doesn't show.

Stop the processes you started, unless the user wants them, and remove temporary files. Then report
in as few lines as the change deserves: the outcome, what you checked, and what is left undone,
unverified or assumed.
