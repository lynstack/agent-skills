# Lynstack agent skills

[![skills.sh](https://skills.sh/b/lynstack/agent-skills)](https://skills.sh/lynstack/agent-skills)

Workflow skills for coding agents: plan a change, prove its tests, find the cause of a bug, and
finish the work properly. They hold a method, not a stack, so they work for any language and any
kind of software, with any agent that reads [Agent Skills](https://agentskills.io). Two more are
[for games](#for-games): design and review them for the people who play.

```bash
npx skills add lynstack/agent-skills
```

## Skills

| Skill                                                            | Used when                              | What it makes the agent do                                                                                              |
| ---------------------------------------------------------------- | -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| [plan-change](skills/plan-change/SKILL.md)                       | before building a feature or a change  | walk the cases that usually break later, reuse what the project has, get a risky design reviewed, split it into commits |
| [prove-tests](skills/prove-tests/SKILL.md)                       | writing or reviewing tests             | see each test fail when the behavior it guards is broken                                                                |
| [find-cause](skills/find-cause/SKILL.md)                         | something doesn't work                 | reproduce, name the cause by evidence, look for it elsewhere, then fix that instead of the symptom                      |
| [finish-change](skills/finish-change/SKILL.md)                   | before a commit, or before "it's done" | run the checks, look at the result, review the whole diff and what it made untrue, report honestly                      |
| [setup-workflow-profile](skills/setup-workflow-profile/SKILL.md) | once per project, optional             | write the project's own facts down where the other four look for them                                                   |

The workflow skills are short (about 700 to 850 words each, loaded only when used) and scale to the
change: a typo gets a look at the diff, and a second agent reviews only what could leak data, lose it
or be hard to undo. Each also works alone, so install only the ones you want:

```bash
npx skills add lynstack/agent-skills --skill find-cause
```

Your agent picks a skill up by itself when the work calls for it. You can also name it: "use
plan-change for this".

## For games

An agent builds a mechanic or a screen that works, and still nobody knows what to do, the reward leads
nowhere or two messages fight for one glance. These two hold a standard for that, for any genre and
engine:

| Skill                                      | Used when                                           | What it makes the agent do                                                                                                       |
| ------------------------------------------ | --------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| [design-game](skills/design-game/SKILL.md) | before building a mechanic, level, screen or reward | say what the player sees, chooses and gets; make room for it in attention, learning and time; decide how it will be proven wrong |
| [review-game](skills/review-game/SKILL.md) | something can be played or seen, or testers spoke   | walk it in the player's order, doubt each finding, rank them with evidence and a fix, name what only people can judge            |

Their advice is marked as research, platform rule or rule of thumb, with sources and what is disputed
([evidence](skills/design-game/references/evidence.md)). They don't replace a playtest: `review-game`
helps to plan one with a handful of people. To fix your game's audience, session length, pillars and
limits once, ask your agent:

> Set up the design profile for this game.

No eval measures these two yet.

## Fit them to your project

The workflow skills work as they are: they read your agent guide, CI config and scripts to learn how
your project is checked. To stop them inferring, ask your agent once:

> Set up the workflow profile for this project.

It explores the repository, shows you a draft, and adds a short **Workflow profile** section to your
`AGENTS.md` or `CLAUDE.md`: the check command, what to ask you first, the risky areas, the cases
every change must consider, the shared mechanisms, how you commit. The
[template](skills/setup-workflow-profile/assets/workflow-profile.md) shows each entry, with an
example.

So the method is updated from here, and your project's facts stay in your repository. Where your
instructions and a skill differ, yours win.

## Models and cost

Measured in December 2026 with Claude Code on five small tasks with hidden traps
([evals/tasks](evals/tasks)), two runs of each, the agent finding the skills by itself:

| Model      | Checks met, without → with | Cost of a task | Time        |
| ---------- | -------------------------- | -------------- | ----------- |
| Haiku 5.5  | 63 → 64 of 76              | $0.01 → $0.01  | 25 s → 37 s |
| Sonnet 5.5 | all → all                  | $0.09 → $0.10  | 18 s → 20 s |
| Opus 5.5   | all → all                  | $0.19 → $0.24  | 25 s → 33 s |

- **A small model gains the most, if it is told to use the skills.** Asked to let people leave a
  team, Haiku 5.5 left every old link, waiting export, alert and cached permission working, in five
  runs of five. With plan-change named in the request, it cut off all of them in four runs of four.
  By itself it rarely loads a skill, so name one, or add this line to your agent guide:

  > Load the `plan-change` skill before you add or change a feature, `find-cause` before you fix a
  > bug, `prove-tests` before you write tests, and `finish-change` before you commit or review.

- **Sonnet 5.5 and Opus 5.5 already got these small tasks right.** Don't add the line for them: they
  load a skill when a task calls for one. What the skills add there is your project's own facts and
  the same way of working each time, which these tasks don't measure.
- Other models and agents can use the skills too, but weren't measured.

No task measures find-cause or setup-workflow-profile yet. These are few runs of small tasks: read
them as a direction. [CONTRIBUTING.md](CONTRIBUTING.md) says how to repeat them.

## Update

```bash
npx skills update
```

`npx skills` records what it installed in `skills-lock.json`. Commit that file, and a teammate gets
the same version with `npx skills install`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [MIT](LICENSE).
