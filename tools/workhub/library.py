"""Tickets and pages shared by the two MCP servers and the viewer."""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGES = HERE / "content" / "pages"
COMMENTS = HERE / "state" / "comments.json"


def _added_comments() -> dict[str, list[dict]]:
    return json.loads(COMMENTS.read_text(encoding="utf-8")) if COMMENTS.exists() else {}


def tickets() -> list[dict]:
    items = json.loads((HERE / "content" / "tickets.json").read_text(encoding="utf-8"))
    added = _added_comments()
    for item in items:
        item["comments"] += added.get(item["key"], [])
    return items


def ticket(key: str) -> dict | None:
    return next((t for t in tickets() if t["key"] == key.strip().upper()), None)


def add_comment(key: str, body: str) -> dict:
    found = ticket(key)
    if found is None:
        raise ValueError(f"No ticket {key}")
    added = _added_comments()
    comment = {"author": "Claude Code (approved by a person)", "body": body}
    added.setdefault(found["key"], []).append(comment)
    COMMENTS.parent.mkdir(exist_ok=True)
    COMMENTS.write_text(json.dumps(added, indent=2, ensure_ascii=False), encoding="utf-8")
    return comment


def pages() -> dict[str, dict]:
    found = {}
    for path in sorted(PAGES.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ")
        found[path.stem] = {"id": path.stem, "title": title, "body": text}
    return found


def matches(query: str, text: str) -> bool:
    """True when any word of the query appears in the text. An empty query matches everything."""
    words = re.findall(r"\w+", query.lower())
    return not words or any(word in text.lower() for word in words)
