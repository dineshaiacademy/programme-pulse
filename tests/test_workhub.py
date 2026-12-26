import pytest

pytest.importorskip("mcp")

from tools.workhub import library  # noqa: E402


def test_ticket_and_policies_are_readable():
    assert "another team is late" in library.ticket("pulse-42")["summary"]
    assert set(library.pages()) >= {"release-readiness-policy", "access-and-data-policy"}


def test_comment_is_saved_with_the_ticket(tmp_path, monkeypatch):
    monkeypatch.setattr(library, "COMMENTS", tmp_path / "state" / "comments.json")
    library.add_comment("PULSE-42", "Agreed with Meera")
    assert library.ticket("PULSE-42")["comments"][-1]["body"] == "Agreed with Meera"
