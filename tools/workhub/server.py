"""Local stand-ins for a ticket system and a document system, spoken to over MCP.

MCP is a simple conversation: the client asks which tools exist, then calls them by name.
This file shows the whole of it, using only what comes with Python.

Usage: python -m tools.workhub.server tickets|documents
"""

import json
import sys

from tools.workhub import library


def search_tickets(query: str = "") -> list[dict]:
    keep = ("key", "summary", "status", "priority")
    return [
        {k: t[k] for k in keep}
        for t in library.tickets()
        if library.matches(query, f"{t['key']} {t['summary']} {t['description']}")
    ]


def get_ticket(key: str) -> dict:
    found = library.ticket(key)
    if found is None:
        raise ValueError(f"No ticket {key}")
    return found


def search_pages(query: str = "") -> list[dict]:
    return [
        {"id": p["id"], "title": p["title"]}
        for p in library.pages().values()
        if library.matches(query, p["body"])
    ]


def get_page(page_id: str) -> str:
    found = library.pages().get(page_id)
    if found is None:
        raise ValueError(f"No page {page_id}")
    return found["body"]


def tool(run, description: str, required: tuple = (), optional: tuple = ()) -> dict:
    return {
        "run": run,
        "listing": {
            "name": run.__name__,
            "description": description,
            "inputSchema": {
                "type": "object",
                "properties": {name: {"type": "string"} for name in (*required, *optional)},
                "required": list(required),
            },
        },
    }


SERVERS = {
    "tickets": (
        "jira-local",
        [
            tool(search_tickets, "Find tickets by keyword. No query lists all.", (), ("query",)),
            tool(get_ticket, "Read one ticket with its comments, e.g. PULSE-42.", ("key",)),
            tool(library.add_comment, "Add a comment that everyone can read.", ("key", "body")),
        ],
    ),
    "documents": (
        "confluence-local",
        [
            tool(search_pages, "Find policies and guides. No query lists all.", (), ("query",)),
            tool(get_page, "Read one page by its id.", ("page_id",)),
        ],
    ),
}


def answer(kind: str, method: str, params: dict) -> dict | None:
    """The reply to one request, or None when the method is unknown."""
    name, tools = SERVERS[kind]
    if method == "initialize":
        return {
            "protocolVersion": params.get("protocolVersion", "2025-06-18"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": name, "version": "1.0"},
        }
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [t["listing"] for t in tools]}
    if method == "tools/call":
        try:
            run = next(t["run"] for t in tools if t["listing"]["name"] == params["name"])
            result, failed = run(**params.get("arguments", {})), False
        except StopIteration:
            result, failed = f"No tool named {params.get('name')}", True
        except (TypeError, ValueError) as error:
            result, failed = str(error), True
        text = result if isinstance(result, str) else json.dumps(result, ensure_ascii=False)
        return {"content": [{"type": "text", "text": text}], "isError": failed}
    return None


def main(kind: str) -> None:
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    for line in sys.stdin:
        if not line.strip():
            continue
        request = json.loads(line)
        if "id" not in request:  # a notification needs no reply
            continue
        result = answer(kind, request["method"], request.get("params") or {})
        reply = {"jsonrpc": "2.0", "id": request["id"]}
        if result is None:
            reply["error"] = {"code": -32601, "message": "Method not found"}
        else:
            reply["result"] = result
        print(json.dumps(reply, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
