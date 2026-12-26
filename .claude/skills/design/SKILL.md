---
name: design
description: Turn approved requirements into a one-page design
argument-hint: "[ticket]"
disable-model-invocation: true
---
Ticket: $ARGUMENTS

1. Check that `docs/work/<ticket>/requirements.md` exists. If not, stop and suggest `/analyse-ticket`.
2. Send the `solution-architect` agent to design the change.
3. Show the person the design and ask whether they approve it or want changes.
4. When they approve, save it as `docs/work/<ticket>/design.md`.

Then stop. The next step is `/build <ticket>`, and the person starts it.
