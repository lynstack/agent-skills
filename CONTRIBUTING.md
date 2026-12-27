# Contributing

Issues and pull requests are welcome, most of all the ones that say what an agent did wrong: the
request, what the skill made it do, and what it should have done.

## What belongs here

- **Method, not stack.** A skill must make sense for a web service in Go, a game in Godot and a
  script in Bash. What is true of one language or one kind of software goes in a reference file that
  the agent reads only when it applies. What is true of one project belongs in that project's
  workflow profile.
- **Games are the one exception**: `design-game` and `review-game` serve one kind of software, whose
  users an agent understands least. They hold for any genre, engine and platform; what is true of one
  game belongs in that game's design profile. Another such group needs its own discussion first.
- **Say how sure a claim is.** Research, a platform's rule and a rule of thumb are told apart, with
  the source in `references/evidence.md`. Open the source before you add or change a number.
- **Only what an agent wouldn't do anyway.** A description costs tokens in every session, a body
  each time it loads, and a step costs far more than its words, as the agent carries it out. A rule
  earns its place by a mistake it prevents. Current models get small tasks right without any skill,
  so a skill must stay out of their way there.
- **Say why.** An agent that knows the reason applies a rule well in a case the rule didn't foresee.
- **Each skill works alone.** People install one at a time, so a skill names another only as "if
  installed", and never links to its files.
- **No dependence on one agent.** Name a capability ("a subagent or a new session"), not a tool.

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
to load them, and the lists in `README.md`, `skills.sh.json` and `evals/`.

To try the skills in a project, install them from your copy: `npx skills add ../agent-skills`.

Two evals use the `claude` command, on your own account:

```bash
python3 scripts/eval_triggers.py
python3 scripts/eval_tasks.py --models sonnet,opus --runs 3
```

Run the first when you change a description: does the agent still pick the right skill for each
request in `evals/triggers.json`? Run the second when you change what a skill tells the agent to do.
It gives small tasks with hidden traps to an agent with the skills and to one without, and compares
what `evals/grade.py` finds, the cost and the time. `--skills` takes folders, so you can compare
your version with the one before. Never put a task's answer in a skill, not even as an example.
Single runs vary a lot: don't conclude from a difference of one or two checks.

## Commits

[Conventional Commits](https://www.conventionalcommits.org), with the skill as the scope:
`fix(find-cause): …`. The body says which mistake the change prevents, and how you saw it.
