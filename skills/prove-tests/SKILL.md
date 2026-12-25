---
name: prove-tests
description: Write tests that fail when the behavior breaks, and prove that they do, in any language or framework. Use this when the work is about tests, such as writing or fixing a suite, a fixture, a fake or a mock, judging whether tests are any good or why a bug got past them, raising coverage, or testing a rule with many cases. Covers proving a test by breaking what it guards, what makes tests hollow, doubles, time and order. Not for finding why a test fails or is flaky.
license: MIT
---

# Proving tests

A green run looks like proof and isn't: a test that passes with its behavior removed says a rule
holds when it doesn't. The proof is having seen it fail for the right reason.

<!-- shared:learn -->

The project's agent guide (`AGENTS.md`, `CLAUDE.md`, …) wins over this skill. Its **Workflow
profile** section, if it has one, states the project's facts by entry. When a step needs an entry
that is missing, and only then, infer it from the CI config, the task runner and `git log`.
<!-- /shared:learn -->

Profile entries used here: **Tests**, **Cases**.

## Choose what to test

Test what the code owns: each rule, its edges (just under, at and just over a limit; empty;
missing), each refusal. Not the language, the framework or a line that only passes a value on.

- Go through the interface its users have, at the lowest layer that shows the behavior.
- Write a rule with several inputs as one table, with the kinds and states in **Cases** that it
  treats differently. Name a case you leave out, and why.
- Use the project's framework, helpers and layout (**Tests**). With no tests yet, use the language's
  built-in runner or a plain script; a framework is a new dependency, to propose.

## Prove each test

Break what it guards (delete the check, flip the comparison), run it, read the failure, restore. One
break for each behavior is enough; batch the breaks in one script, on a copy of the code.

- **See first what the guard holds back.** With it gone, the test really does what it prevented. If
  that deletes, sends, pays or migrates, it must land in a temporary folder or a fake. Otherwise
  don't break it, and say that the test is unproven.
- On the original, undo the exact edit: `git checkout` or `git restore` also discards the
  uncommitted work you are testing.
- If the project has a mutation tool, run it on the changed files instead.
  [references/mutation-tools.md](references/mutation-tools.md) says how for each language; read it
  only then, or when asked to add one.

Say in a line what you broke and which test failed. When a break fails no test, it is one of these:

1. **Something else fails first**, so the condition is never reached. Make every other one pass.
2. **The assertion holds either way.** "Nothing was sent" is also true of a crash. Assert what did
   happen too, and exactly: the value, the count, the kind of error; not "at least one", "not null"
   or "doesn't throw".
3. **A double does more or less than the real code**, so the test proves the double.

## When behavior must stay the same

A refactoring, a port or a bulk rename adds nothing to see fail. Record what the code does over many
inputs before the change (outputs, or a hash of state over seeded runs) and require the same after.
Prove the comparison like a test: a break in the moved code must change it. It is blind to what its
inputs never reach, so check them against **Cases** first.

## Keep them honest

- **Doubles** stand only for what you can't run: the network, a paid service, the clock. They call
  the project's real rules, record what they were sent, and can fail as the real one does.
- **Time and order**: pin the clock, randomness and time zone. Wait for an event, never a real
  sleep. A test passes alone and in any order, and puts back what it changes.
- **Never** lower a threshold, skip a test or loosen an assertion to get a pass. Coverage shows what
  no test ran, not that what ran was checked.
- A helper that a second file needs moves to a shared place, in the same change.
