"""Works out whether a release is on track, from the dependencies it is waiting for."""

from datetime import date

MINIMUM_DAYS = 5
SEVERITY = ["green", "amber", "red"]


def assess(release: dict, on: date) -> dict:
    level = "green"
    reasons = []
    target = date.fromisoformat(release["target_date"])
    for dependency in release["dependencies"]:
        if not dependency["blocking"] or dependency["status"] == "done":
            continue
        due = date.fromisoformat(dependency["due_date"])
        days_left = (target - due).days
        if due < on:
            found, message = "red", f"{dependency['team']} is {(on - due).days} days late"
        elif days_left < MINIMUM_DAYS:
            found, message = "amber", f"Only {days_left} days between delivery and release"
        else:
            continue
        level = max(level, found, key=SEVERITY.index)
        reasons.append({**dependency, "message": message})
    return {"level": level, "reasons": reasons}
