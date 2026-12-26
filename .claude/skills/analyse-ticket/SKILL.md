---
name: analyse-ticket
description: Turn a ticket into approved requirements
argument-hint: "[ticket, for example PULSE-42]"
disable-model-invocation: true
---
Ticket: $ARGUMENTS

1. Send the `requirements-analyst` agent to analyse the ticket.
2. Show the person its full report.
3. Ask the person to settle each decision, one question each, with the recommended answer first. Do not answer for them. If you cannot ask questions in this session, stop here.
4. Save the agreed result in `docs/work/<ticket>/requirements.md`: goal, decisions (with who decided), requirements, not included.
5. Offer to add a short summary of the decisions to the ticket as a comment. Add it only if the person agrees.

Then stop. The next step is `/design <ticket>`, and the person starts it.
