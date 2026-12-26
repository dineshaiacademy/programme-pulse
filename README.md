# Programme Pulse

A practice app for learning how AI agents and people share the work of software delivery. It shows releases and the teams they depend on. All names, dates and costs are invented.

By [Dinesh AI Academy](https://dineshaiacademy.com/).

## Run it

```powershell
py -3.14 -m venv .venv
.venv\Scripts\pip install -r requirements.txt -r requirements-dev.txt
.venv\Scripts\python -m uvicorn app.main:app --port 8000
```

Open http://localhost:8000. To read the sample tickets and policies, run this in a second terminal and open http://localhost:8090:

```powershell
.venv\Scripts\python -m uvicorn tools.workhub.viewer:app --port 8090
```

## From ticket to release

Open the folder in Claude Code and approve the two local MCP servers.

| Step | Command | A person decides |
|---|---|---|
| 1. Requirements | `/analyse-ticket PULSE-42` | How to settle gaps and conflicts |
| 2. Design | `/design PULSE-42` | Whether the design is right |
| 3. Build and test | `/build PULSE-42` | Whether the evidence is enough |
| 4. Review | `/review-change <branch> PULSE-42` | Merge, change or reject |
| 5. Release | Automatic after a merge | Whether to deploy |

## Where things are

| Folder | What it holds |
|---|---|
| `CLAUDE.md` | Standing instructions for Claude Code |
| `.claude/agents` | Five specialists and what each may touch |
| `.claude/skills` | The four commands above |
| `.claude/settings.json` | What is allowed, asked about or blocked |
| `.claude/hooks` | Rules that run as code, so a prompt cannot override them |
| `.mcp.json` | Connections to the ticket and document systems |
| `tools/workhub` | Local stand-ins for Jira and Confluence |
| `infra` | AWS staging, and an Azure equivalent |

The stand-ins are not Atlassian products. To use the real ones, replace the two entries in `.mcp.json` with Atlassian's MCP server, then update the tool names in `.claude/agents` and `.claude/settings.json`.
