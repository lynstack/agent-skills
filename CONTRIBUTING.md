# Contributing

Issues and pull requests are welcome, most of all the ones that say what an agent did wrong: the
request, what the skill made it do, and what it should have done.

## What belongs here

This repository holds all skills that Lynstack shares, of two kinds:

| | Method | Knowledge |
| --- | --- | --- |
| Holds | a way of working | what a technology does, and what to do about it |
| True for | every language, or every game | the versions and devices it names |
| Goes out of date | hardly | with each release |
| Example | `find-cause`, `design-game` | an engine, an SDK, a store |
| Must have | the introduction and profile of its family | a line `**Verified on:**` in every document |

**Every skill:**

- **Only what an agent wouldn't do anyway.** A description costs tokens in every session, a body
  each time it loads, and a step costs far more than its words, as the agent carries it out. A rule
  earns its place by a mistake it prevents. Current models get small tasks right without any skill,
  so a skill must stay out of their way there.
- **Up to date.** What a skill tells an agent to use is what its makers recommend today.
- **Say why.** An agent that knows the reason applies a rule well in a case the rule didn't foresee.
- **Each skill works alone.** People install one at a time, so a skill names another only as "if
  installed", and never links to its files.
- **No dependence on one agent.** Name a capability ("a subagent or a new session"), not a tool.
- **Public.** The reader knows nothing of the project a lesson came from, and must not learn of it:
  no name of a project, product, person or customer, no path, key, account or id, in the files, the
  examples or the commits. Give what the lesson depends on instead: the engine, the version, the
  device, the kind of scene. `check.py` finds only the plain slips.

**A method skill** must make sense for a web service in Go, a game in Godot and a script in Bash.
What is true of one kind of software goes in a reference file that the agent reads only when it
applies; what is true of one project, in that project's profile. The game design skills are the one
family for a kind of software: they hold for any genre, engine and platform. Another family needs its
own discussion first. Research, a platform's rule and a rule of thumb are told apart, with the source
in `references/evidence.md`: open the source before you add or change a number.

**A knowledge skill** is a record of what was seen:

- **For each lesson**: what you see, why it happens, what to do, how to check that it worked. Leave
  out what the vendor's own guide says plainly, and link to that.
- **How sure**: *documented* with a link, *measured* or *seen* with the version and device, or
  *likely* for an explanation that nobody proved. Say what was never tried, most of all a real
  device, a release build and the store.
- **A number is an example**, from one device and one scene. Say so, and say how to measure it again.
- **Code is run, not only read.** `python3 scripts/check_samples.py` compiles every sample as it stands on
  the page, with deprecated calls as errors, and runs what can run without a device
  ([samples](samples/README.md)). Run it when a sample, a version or a file there changes, and say on the
  page what was tried. A new page with code needs a file in `samples/` that asks for it.
- **Nothing on its way out.** Never advise what its vendor calls deprecated or discouraged, or is about to
  replace. Before you add or renew a page, look up every API, setting and tool it names in the vendor's
  documentation and in the changelog, the part for the next version too. Name an old way only to say what
  replaced it and since when.
- **When something changed**: test the lesson again, then correct it and its `**Verified on:**`. Remove
  a workaround that a release made needless. Never raise a version you didn't test.

## Where a lesson goes

1. **Only true in one project** (its events, its prices, where it asks for consent): that project's own
   docs.
2. **A skill covers the job already**: there. A second vendor for the same job is a new file in
   `references/`, not a new skill, as people ask for a job ("add ads"), not for a vendor, and only the
   file that applies is read.
3. **No skill covers the job**: a new skill, named after the job. It needs a row in the README under its
   group, its name in that group in `skills.sh.json`, and requests in `evals/triggers.json`: some that
   should load it, and one nearby that shouldn't. A new group is a new title in `skills.sh.json` and
   the same heading in the README. `check.py` names whatever is missing.

Skills follow the [specification](https://agentskills.io/specification): `SKILL.md` under 500 lines,
details in `references/`, templates in `assets/`, all linked from `SKILL.md`.

## Check a change

```bash
python3 scripts/check.py
python3 -m unittest discover tests
uvx --from skills-ref agentskills validate skills/<name>
```

`check.py` needs Python 3.9 or later and nothing else. Beyond the specification, it keeps the parts
that depend on each other in step: the introductions the skills share, the profile entries they read,
the references they hold copies of, the names they call each other by, the line that tells an agent
to load them, and the lists in `README.md`, `skills.sh.json` and `evals/`. The families of method
skills are listed in `FAMILIES` there; any other skill counts as knowledge.

To try the skills in a project, install them from your copy: `npx skills add ../agent-skills`.

Two evals use the `claude` command, on your own account:

```bash
python3 scripts/eval_triggers.py
python3 scripts/eval_tasks.py --models sonnet,opus --runs 3
```

Run the first when you change a description: does the agent still pick the right skill for each
request in `evals/triggers.json`? The requests are made in a copy of `evals/project`, a shop with a small game:
when a new one speaks of a file or a feature, put it there, or the agent finds nothing and asks back
instead of loading a skill. Run the second when you change what a skill tells the agent to do.
It gives small tasks with hidden traps to an agent with the skills and to one without, and compares
what `evals/grade.py` finds, the cost and the time. `--skills` takes folders, so you can compare
your version with the one before. Never put a task's answer in a skill, not even as an example.
Single runs vary a lot: don't conclude from a difference of one or two checks.

## Commits

[Conventional Commits](https://www.conventionalcommits.org), with the skill as the scope:
`fix(find-cause): …`. The body says which mistake the change prevents, and how you saw it.
