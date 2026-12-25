# Workflow profile template

Copy the section below into the agent guide. Replace what is in brackets, and delete every entry
you have nothing for.

```markdown
## Workflow profile

Facts about this project for the workflow skills (`plan-change`, `prove-tests`, `find-cause`,
`finish-change`). A change that makes a line here untrue updates it.

- **Checks**: [the command that runs before every commit]. Also: [what else to run, by what
  changed: "a migration: `make db-test`"; for a slow one, how long it takes and what it can't share:
  "the device tests: 20 min, one run at a time"].
- **Ask first**: [what needs the user's approval before it is done: a new dependency, the schema, a
  release, anything that costs money]. Never: [what is never done here].
- **Risky changes**: [areas whose design and code get a fresh review: authorization, billing, the
  save format].
- **Cases**: [the kinds and states every change must consider: "an order is a draft, paid, refunded
  or archived; a user may be a guest"].
- **Shared mechanisms**: [problem → what solves it here, by name and path: "a retried write →
  `with_idempotency_key` in `core/writes.py`"].
- **Tests**: [layers and where each goes; shared helpers, fakes and case tables; the mutation
  command, if there is one].
- **Reproducing**: [the layers to try, lowest first, with their commands; how to get logs; what CI
  has that a laptop doesn't].
- **Seeing it**: [how to run it and where to look, in the built product where it differs from the
  development view; sizes, devices, languages and modes to check].
- **Commits**: [the message form, with an example; whether work ends in a commit, on which branch;
  how changes a user notices are recorded].
```

## Example

A Django shop, with its docs doing most of the work:

```markdown
## Workflow profile

Facts about this project for the workflow skills (`plan-change`, `prove-tests`, `find-cause`,
`finish-change`). A change that makes a line here untrue updates it.

- **Checks**: `make check` (ruff, mypy, pytest). Also: a migration: `make migrate-dry-run`.
- **Ask first**: a new dependency; a migration that rewrites `orders`; any call to the live payment
  provider. Never: edit a migration that was released.
- **Risky changes**: `billing/`, `accounts/permissions.py`, webhooks.
- **Cases**: an order is a draft, paid, part-refunded, refunded or archived. A buyer may be a guest.
  Prices are in the currency of the order, not the shop's.
- **Shared mechanisms**: a write that may be sent twice → `idempotent()` in `core/writes.py`; money
  → `core/money.py`, never a float; a background job → `jobs/outbox.py`.
- **Tests**: beside the code; factories in `testing/factories.py`; the payment provider's fake is
  `testing/fake_pay.py`. Mutation: `make mutate`.
- **Reproducing**: pytest first, then `make shell` on the seeded database. CI runs on Postgres; a
  laptop may be on SQLite.
- **Seeing it**: `make run`, port 8000; check at 375 px and 1280 px, in English and French.
- **Commits**: `area: what changed`, imperative. Commit to a branch; a person merges.
```
