# Cases by kind of software

More questions for step 2 of the skill, "Walk the hard cases", under the same labels. Read only the
section for the kind of software you are changing, and take the questions that apply. They are
questions to answer, not features to build: pass over the others without writing them down.

- [Services and APIs](#services-and-apis)
- [User interfaces](#user-interfaces)
- [Libraries and CLIs](#libraries-and-clis)
- [Data pipelines and jobs](#data-pipelines-and-jobs)
- [Games](#games)
- [Embedded programs](#embedded-programs)
- [Infrastructure and configuration](#infrastructure-and-configuration)

## Services and APIs

- **State changes**: a session, token, signed link, cached response or open connection that
  outlives a role change, a revocation, a password change or a deletion; an id or name reused by a
  new record.
- **Concurrency**: check-then-write without a lock, a condition or a unique constraint; two
  instances running the same job; a webhook delivered twice or out of order.
- **Failure**: a client that retries a write whose response was lost; a timeout shorter than the
  work; the database committed and the message not sent, or the reverse.
- **Security**: another tenant's id in the request; mass assignment; an error telling "not yours"
  from "doesn't exist"; secrets or personal data in logs, URLs and analytics.
- **Compatibility**: old clients during a rolling deploy; old code reading the new schema, and new
  code the old one, while both run.
- **Cost**: a query that reads the whole table; N+1 calls; an unbounded list; a lock held during a
  network call; a response with no size limit.

## User interfaces

- **Kinds**: no data, one item, very many; very long text; right-to-left and longer languages; a
  signed-out or read-only user.
- **State changes**: the same account open in two tabs or devices; a page open across a deploy; a
  draft whose record was deleted.
- **Concurrency**: a double click; an older response arriving after a newer one; leaving the screen
  during a request.
- **Failure**: offline, slow, an expired session in the middle of a form. The user's input survives
  all of them.
- **People**: keyboard alone, a screen reader, focus after a dialog closes, contrast, reduced
  motion, touch targets, phone and desktop sizes, light and dark.

## Libraries and CLIs

- **Kinds**: empty input, a missing file, a directory where a file is expected, stdin, paths with
  spaces or non-ASCII characters, every supported OS and runtime version.
- **Concurrency**: called from two threads, or reentered from a callback; two runs on one folder.
- **Failure**: interrupted midway (is the output half written?); exit codes; errors to stderr; what
  a caller can catch.
- **Compatibility**: anything exported is an interface, as are flags, output that scripts parse,
  default values, error types and the minimum runtime.
- **Security**: untrusted input reaching a shell, a path, a template or a deserializer.
- **Cost**: install size, startup time, a new transitive dependency for every user.

## Data pipelines and jobs

- **Kinds**: an empty batch, duplicates, late records, nulls, a new column, another encoding, time
  zones and daylight saving changes, the first run and a backfill.
- **Concurrency**: two runs overlapping; a run reading what another is writing.
- **Failure**: rerunning after a partial failure must neither double nor skip; one bad record must
  not silently drop the rest.
- **State changes**: a schema or a definition changing under data already written with the old one.
- **Security**: personal data copied to a place with looser access, or kept after it was deleted at
  the source.
- **Cost**: the full history against one day; spend per run times runs.

## Games

- **Kinds**: the weakest supported device, each input method, frame rate and screen shape; each
  level of quality and difficulty; assets at, just under and over their budget.
- **State changes**: a save file from an older version; an id or name that saves, scenes or data
  files hold, renamed or removed (it compiles, and what they held is gone); a setting changed in
  the middle of a scene; the app sent to the background and back.
- **Concurrency**: events in the same frame; an object freed while something still refers to it; a
  peer's update arriving late.
- **Failure**: power or connection lost during a save; a missing or corrupt asset.
- **Compatibility**: a random call added or moved, which shifts every later result and so each
  replay, seed and recorded run; a number that content was tuned against (damage, price, speed),
  measured over many runs before and after, not judged by reading; a generated or baked asset left
  older than its source.
- **People**: readable at real size and distance; playable without relying on color or sound alone;
  the tutorial, tooltip and store text that still state the old rule, in each language.
- **Cost**: frame time, memory, battery, storage and download size, measured in the build on the
  device, not in the editor.

## Embedded programs

- **Kinds**: each hardware revision and sensor variant; the smallest memory; a reading at the edge
  of its range, and none at all; a clock that was never set.
- **State changes**: settings and data written by older firmware; a device that skipped versions; a
  reset or a wake from sleep in the middle of an operation.
- **Concurrency**: an interrupt between a read and its write; data shared between an interrupt and
  the main loop; a peer's message arriving late or twice.
- **Failure**: power lost during a write or an update, with a way back to firmware that boots; a
  watchdog reset; a peripheral that never answers.
- **Security**: a debug port or default credential left open; an update installed before it is
  verified.
- **Compatibility**: the protocol and the stored format, while devices in the field run older
  firmware.
- **Cost**: stack and heap at the worst case, time inside an interrupt, power for each wake, wear
  from frequent writes to flash; measured on the device.

## Infrastructure and configuration

- **Kinds**: each environment; a fresh setup and an upgrade; the setting absent, empty or wrong.
- **State changes**: a resource renamed (and so destroyed and created again); a rotated secret
  still held by a running process.
- **Concurrency**: two deploys at once; old and new versions running side by side.
- **Failure**: a deploy stopped halfway; a rollback after the data has changed; the monitor itself
  being down.
- **Security**: permissions wider than the task needs; a secret in a log, an image layer or state.
- **Cost**: the monthly price, and what happens at a quota.
