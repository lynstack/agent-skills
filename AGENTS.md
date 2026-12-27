# Lynstack agent skills — agent instructions

Public skills in the Agent Skills format: language-neutral workflow skills, and a group for games.
[README.md](README.md) says what each is for; [CONTRIBUTING.md](CONTRIBUTING.md) what belongs in a
skill, how to check a change and how to commit. Read both first.

- The readers are agents in projects you know nothing about. Before you add a rule, test it against a
  web service, a library and a game: if it fails one, it belongs in a reference file or a project's
  profile. The game skills (`design-game`, `review-game`) are the one group for a kind of software:
  test their rules against an action game, a puzzle and a story or management game instead.
- Nothing private: no internal project, customer, path or incident, in the files or the commits.
- An installed skill has only its own folder. Nothing in `skills/<name>/` may rely on another file of
  this repository.

## Workflow profile

Facts about this project for the workflow skills (`plan-change`, `prove-tests`, `find-cause`,
`finish-change`). A change that makes a line here untrue updates it.

- **Checks**: `python3 scripts/check.py && python3 -m unittest discover tests`. Also: a changed
  description: `python3 scripts/eval_triggers.py`; a changed instruction: `scripts/eval_tasks.py`. Both
  spend the user's credits, so ask first.
- **Ask first**: a new skill; renaming or removing one, which breaks installed copies and lock files;
  renaming a profile entry, which projects have written down; pushing and releasing.
- **Risky changes**: descriptions (they decide when a skill loads), the entries of both profiles, the
  introductions the skills share.
- **Shared mechanisms**: text that several skills repeat is marked `shared:learn`, or `shared:play`
  in the game skills. A reference file of the same name in two skills, such as `evidence.md`, is one
  text: edit one and copy it. `scripts/check.py` keeps both identical.
- **Tests**: `tests/test_check.py`, one table entry for each rule of `check.py`. No mutation
  tool. The tasks in `evals/tasks` carry traps on purpose: don't fix their code or docs.
