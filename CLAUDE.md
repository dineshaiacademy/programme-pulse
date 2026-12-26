# Programme Pulse

A small FastAPI app that shows releases and the teams they depend on. All data is sample data.

## Commands
- Tests: `.venv/Scripts/python -m pytest`
- Lint: `.venv/Scripts/ruff check .`
- Run: `.venv/Scripts/python -m uvicorn app.main:app --port 8000`

## Where rules come from
- Tickets are in the `jira-local` MCP server. Policies and guides are in `confluence-local`.
- An approved policy page outranks a ticket. If they disagree, stop and ask a person. Never pick one silently.
- Agreed requirements and designs are saved in `docs/work/<ticket>/`.

## How we work
- One branch per ticket: `feature/<ticket>-<short-name>`. Never work on `main`.
- Follow the architecture guide and the definition of done.
- Do not change existing tests or add packages unless a person agrees.
- People approve requirements, design, merge and deployment. Agents do not.
- Write to the person in plain English. They may not read code.
