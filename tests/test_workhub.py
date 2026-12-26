import json

from tools.workhub import library
from tools.workhub.server import answer


def call(kind: str, name: str, **arguments) -> dict:
    return answer(kind, "tools/call", {"name": name, "arguments": arguments})


def test_ticket_and_policies_are_readable():
    ticket = json.loads(call("tickets", "get_ticket", key="pulse-42")["content"][0]["text"])
    assert "another team is late" in ticket["summary"]
    page = call("documents", "get_page", page_id="release-readiness-policy")
    assert "5 working days" in page["content"][0]["text"]


def test_problems_are_reported_not_hidden():
    assert call("tickets", "get_ticket", key="PULSE-999")["isError"]
    assert call("documents", "get_ticket", key="PULSE-42")["isError"]
    assert answer("tickets", "unknown/method", {}) is None


def test_comment_is_saved_with_the_ticket(tmp_path, monkeypatch):
    monkeypatch.setattr(library, "COMMENTS", tmp_path / "state" / "comments.json")
    call("tickets", "add_comment", key="PULSE-42", body="Agreed with Meera")
    assert library.ticket("PULSE-42")["comments"][-1]["body"] == "Agreed with Meera"
