---
name: setup-workflow-profile
description: Set up or refresh a project's "Workflow profile", the short section of its agent guide (AGENTS.md, CLAUDE.md or similar) that tells the plan-change, prove-tests, find-cause and finish-change skills the project's own commands, risky areas, cases, shared mechanisms and commit rules. Use this when the user asks to set up, configure or adapt these workflow skills for a repository, to write or update its workflow profile, to bring a project onto this workflow, or to replace a project's own copies of such skills. Not for CI workflows such as GitHub Actions, not for a general agent guide from scratch, and not needed before using the other skills.
license: MIT
---

# Setting up the workflow profile

The workflow skills hold the method; a project's facts stay in the project, where they are
versioned with the code they describe. The profile is where the skills look for them. They work
without one by inferring, which costs time in each session and can go wrong; a profile makes it
certain.

## 1. Explore

Read what exists before asking anything:

- the agent guide: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules`,
  `.github/copilot-instructions.md`, and which of them imports or links to which; a **Workflow
  profile** already there;
- what CI runs, the task runner and its scripts, git hooks;
- the README, the contributing guide, design docs;
- the last 30 or so commits: the message form, what gets fixed again and again, files that change
  together;
- the tests: layers, helpers, fakes, a mutation tool;
- the linter and the formatter, and what runs them: a config file that no command uses checks nothing;
- project skills that already describe a workflow (`.claude/skills`, `.agents/skills`).

Run the check command you are about to write down, if it is safe and local: a profile naming a
command that fails misleads every later session. Note how long a slow one takes. See also what a
failure looks like, in a failed CI run or with a test you break and restore: a command that exits 0,
or gives a count without naming what failed, costs each later session a hunt. Say in the entry where
the name is found, or propose fixing the command.

**No linter or formatter?** Offer one, and leave the decision to the user: it is a new tool.

- Take what the language brings along or its community has settled on, not a second one beside it.
- Try it first without letting it write, and count. If that means a download, ask before it. Thousands of places mean that the code has a style of
  its own, or none. Then the choice is: all at once in a commit of its own, only files that change
  anyway, or no formatter. Show a few of the places with the count.
- Rules that find mistakes come before rules of taste. Leave out a rule whose findings nobody would fix.
- "Unused" isn't always without effect: a call whose result nobody reads may draw a random number, write
  a file or register something. Keep such a call, and compare what the program makes before and after.
- One command for it, in **Checks** and in CI.

## 2. Draft

Fill in [assets/workflow-profile.md](assets/workflow-profile.md). It explains each entry. Aim for
under 60 lines, as the agent guide is loaded in every session:

- **Link, don't copy.** When a doc already states a fact, the entry points to it.
- **Only what a newcomer couldn't guess.** "Write clean code" changes nothing; "the totals table is
  updated only by `post_entry()`" does.
- **Only what you found.** Each line rests on a file, a command you ran or an answer the user gave.
  Leave out an entry you have nothing for: the skills infer it.
- **Evidence over taste** for risky areas and cases: what past fixes and incidents show.
- **In a game**, [references/games.md](references/games.md) says what each entry tends to hold, with
  Unity and without.
- When a list outgrows a few lines, move it to the project's docs and link to it.

Keep the heading and the entry names exactly as in the template, in English, whatever language the
text is in: the skills look them up by name.

**Replacing a project's own workflow skills**: sort each of their rules. A project fact goes into
the profile or a doc; a rule these skills already hold is dropped; a rule of method they don't hold
goes in the agent guide. List for the user where each went, and delete the old skills only after
they agree.

## 3. Confirm and write

Show the user the draft, and ask in one go only what the repository couldn't tell you: usually
**Ask first**, and whether work ends in a commit. Offer a recommended answer to each. If nobody can
answer, write what you found and list the open questions in your report.

Then write it:

- into the guide that exists; when several do, the one the others import or link to;
- when none does, into a new `AGENTS.md`, plus a `CLAUDE.md` holding `@AGENTS.md` if the project is
  used with Claude Code, which reads that file;
- replacing an existing profile in place, and touching nothing else in the guide.

Small, fast models seldom load a skill unasked. If the project is worked on with one, offer to add
this line to the guide, outside the profile; larger models don't need it, and it makes them load
skills for small changes too:

> Load the `plan-change` skill before you add or change a feature, `find-cause` before you fix a bug,
> `prove-tests` before you write tests, and `finish-change` before you commit or review.

## 4. Check it

Follow every link, and run every command that is safe. Then read the profile as an agent that knows
nothing else of the project, and ask for each line what it would do differently because of it.
Delete the lines with no answer.

Report where the profile is, what you left out, and what is still open. It needs refreshing when a
command, a risky area or a shared mechanism changes: a change that does so updates it in the same
commit.
