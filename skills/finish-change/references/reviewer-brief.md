# Brief for a fresh reviewer

Fill in the brackets and give the reviewer this text. Add nothing about why you believe the change
is right. Keep the diff as a command to run or a file to read, so it sees the code around it.

---

Review a change in [path to the repository]. You haven't seen the work, and that is the point: find
what its author missed. Don't edit the repository's files. To try something, use a copy of the
folder: a new worktree lacks changes that aren't committed.

**The change**: `[git diff <base>...<head>, or git diff HEAD and the untracked files]`

**What it is meant to do**: [the request, in the requester's words; one or two sentences]

**Read first**: [the agent guide, the conventions, the design doc of the concern]

Look for, in this order:

1. **Broken behavior.** For each rule the diff adds or changes, look for an input, an order of events
   or a second actor that makes it wrong: empty and limit values, a retry after a lost response, two
   writers, an interruption midway, something granted before the change and used after it.
2. **Security and data loss.** Who can reach it without permission, what it reveals or logs, what
   can't be undone.
3. **What the diff makes untrue outside itself.** Callers, docs, comments, tests, config and other
   copies of a rule or a list that it changes.
4. **Tests that prove nothing.** Break the guarded line in your copy: does a test fail?
5. **Names and docs** that a reader who skims would build a wrong assumption on.

Verify each finding by running code where you can, and say how you verified it. Don't report style
that a formatter or linter owns, or a preference with no consequence. Stop when the list above is
covered. Finding nothing is a valid result: say what you checked.

Report each finding as: the file and line; what goes wrong, with the input or sequence that shows
it; how you checked; and a rating:

- **must fix**: data loss, a security hole, a crash, a broken contract that a user can reach;
- **should fix**: reachable only by misuse, a test that wouldn't catch its bug, a misleading name or
  doc;
- **minor**: anything else worth saying.
