from datetime import date

import pytest

from app.risk import assess

TODAY = date(2027, 1, 11)


def release(due: str, status: str = "in_progress", blocking: bool = True) -> dict:
    return {
        "target_date": "2027-01-29",
        "dependencies": [
            {"id": "D1", "team": "Payments", "title": "API", "due_date": due,
             "status": status, "blocking": blocking}
        ],
    }


@pytest.mark.parametrize(
    ("due", "level"),
    [
        ("2027-01-08", "red"),
        ("2027-01-11", "green"),
        ("2027-01-20", "green"),
        ("2027-01-26", "amber"),
        ("2027-01-28", "amber"),
    ],
)
def test_level_depends_on_due_date(due, level):
    assert assess(release(due), TODAY)["level"] == level


def test_finished_and_non_blocking_work_is_ignored():
    assert assess(release("2027-01-08", status="done"), TODAY)["level"] == "green"
    assert assess(release("2027-01-08", blocking=False), TODAY)["level"] == "green"


def test_reason_explains_the_problem():
    reason = assess(release("2027-01-08"), TODAY)["reasons"][0]
    assert reason["team"] == "Payments"
    assert reason["message"] == "Payments is 3 days late"


def test_every_release_has_a_status(get):
    for user in ("meera", "arun", "northline"):
        assert all("risk" in r for r in get("/api/releases", user=user).json())
