"""Local stand-ins for a ticket system and a document system, spoken to over MCP.

Usage: python -m tools.workhub.server tickets|documents
"""

import sys

from mcp.server import MCPServer

from tools.workhub import library


def tickets_server() -> MCPServer:
    server = MCPServer("jira-local")

    @server.tool()
    def search_tickets(query: str = "") -> list[dict]:
        """Find tickets by keyword. Leave the query empty to list all tickets."""
        keep = ("key", "summary", "status", "priority")
        return [
            {k: t[k] for k in keep}
            for t in library.tickets()
            if library.matches(query, f"{t['key']} {t['summary']} {t['description']}")
        ]

    @server.tool()
    def get_ticket(key: str) -> dict:
        """Read one ticket with its description and comments, for example PULSE-42."""
        found = library.ticket(key)
        if found is None:
            raise ValueError(f"No ticket {key}")
        return found

    @server.tool()
    def add_comment(key: str, body: str) -> dict:
        """Add a comment to a ticket. Everyone on the ticket can read it."""
        return library.add_comment(key, body)

    return server


def documents_server() -> MCPServer:
    server = MCPServer("confluence-local")

    @server.tool()
    def search_pages(query: str = "") -> list[dict]:
        """Find policy and guide pages by keyword. Leave the query empty to list all pages."""
        return [
            {"id": p["id"], "title": p["title"]}
            for p in library.pages().values()
            if library.matches(query, p["body"])
        ]

    @server.tool()
    def get_page(page_id: str) -> str:
        """Read one page by its id, for example release-readiness-policy."""
        found = library.pages().get(page_id)
        if found is None:
            raise ValueError(f"No page {page_id}")
        return found["body"]

    return server


if __name__ == "__main__":
    kinds = {"tickets": tickets_server, "documents": documents_server}
    kinds[sys.argv[1]]().run()
