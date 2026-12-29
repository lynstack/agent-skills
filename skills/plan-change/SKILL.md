---
name: plan-change
description: Design a feature or behavior change before writing its code, in any language or kind of software. Use this when a change adds or alters a feature, an interface (API, command, public function), stored data or a schema, permissions, or anything kept and used later (sessions, links, caches, files), and whenever the user asks for a plan, a design or the best way to build something. It finds the smallest complete change, the places it must reach and the cases that break later. Not for a bug whose cause is unknown, a small edit inside one function, or a question about existing code.
license: MIT
---

# Planning a change

The bugs that cost most are decided before any code exists: a place the change didn't reach, or
someone still holding what they were granted before it.

**Keep it in proportion.** Think the steps through and write down only what step 4 asks for. Don't
load other skills or start agents for a change you can hold in your head.

<!-- shared:learn -->

The project's agent guide (`AGENTS.md`, `CLAUDE.md`, …) wins over this skill. Its **Workflow
profile** section, if it has one, states the project's facts by entry. When a step needs an entry
that is missing, and only then, infer it from the CI config, the task runner and `git log`.
<!-- /shared:learn -->

Profile entries used here: **Cases**, **Shared mechanisms**, **Ask first**, **Risky changes**.

## 1. Find the smallest complete change

Read the code that decides and its callers; a name or a search excerpt is only a claim about them.
Then list every place the change must reach: callers, tests, docs, config, messages, and other
copies of the same fact or rule, perhaps in another language or form. Being small is about the
solution, never about skipping one of those.

Take the first of these that fully works: nothing new, because the need is already met; what the
project has (**Shared mechanisms**); the standard library or platform; an installed dependency; the
least new code. Add no option, layer or setting that nobody asked for. When another feature built
for itself what you now need, move it to a shared place instead of copying it.

What the change newly calls, installs or sets must not be deprecated, discouraged or about to be
replaced, even if the code next door still uses it. Where you can't be sure, look in the docs or the
source of the version the project has: your memory is older than the release. If the oldest version
the project supports has only the old way, use that and say so. Name the other uses you saw; they
are a change of their own.

## 2. Walk the hard cases

Take the ones that apply. For each, name what handles it; where nothing does, close the gap in the
shared place, not with a special case.

- **State changes** (it takes away, renames, expires or deletes): What was handed out before (a
  session, link, token, cached copy, queued job, file, reference)? Does it still work, and should
  it? Follow each thing it granted, and what those granted in turn.
- **Concurrency** (it checks, then writes): Can the answer change in between: two at once, one
  twice, a retry after a lost response? Check and write under one lock, condition or transaction.
- **Failure** (it writes or sends in steps): What is left when it stops halfway, or a dependency
  fails? What does the user keep and see?
- **Security** (it lets someone do or see something): Who can call it, and what do an error, a log
  or a guess reveal?
- **Compatibility** (it alters what others use): Who depends on the old shape: clients, stored data,
  scripts? Ask whether they must keep working; don't assume it.
- **Kinds** (it takes input): Empty, missing, at the limit and one past it, very large, and each
  kind in **Cases**.
- **People** (it shows something): Loading, empty, error; keyboard and screen reader; small screens;
  each language.
- **Cost** (it runs often, or costs money): What makes it grow, and the price or size at the largest
  input. Measure what you claim.

For a large or unfamiliar design, [references/cases.md](references/cases.md) has more questions for
each kind of software, under the same labels. Read only the section for yours.

## 3. Ask and review only where it pays

Ask the user before what is on the **Ask first** list; with none: a new dependency or paid service,
changes to a schema or stored data, deleting data, publishing, and breaking a public interface.

When a wrong design would leak or lose data, lose money or be hard to undo, or is on the **Risky
changes** list, have it attacked before building: give one subagent or new session the plan and the
paths, not your reasoning, and ask for a sequence of events that breaks it. Check what it finds.

## 4. Say it, then build it

Scale the plan to the change: one line, or the cases that need handling with what handles each and
the test that will prove it, then open questions with your recommendation. Split work into commits
that each pass the checks, a shared mechanism before what uses it. If the user wanted only a plan,
or a question blocks you, stop there. Otherwise build it.
