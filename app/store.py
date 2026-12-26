"""Read-only access to the sample releases."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "releases.json"


def all_releases() -> list[dict]:
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def find_release(release_id: str) -> dict | None:
    return next((r for r in all_releases() if r["id"] == release_id), None)
