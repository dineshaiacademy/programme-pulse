"""Decides what each role may see. Every release leaves the API through release_view()."""

from app.users import User

COMMERCIAL_FIELDS = {"budget_inr", "cost_inr"}


def _without_commercials(item: dict) -> dict:
    return {key: value for key, value in item.items() if key not in COMMERCIAL_FIELDS}


def release_view(release: dict, user: User) -> dict:
    if user.role != "vendor":
        return release
    view = _without_commercials(release)
    view["dependencies"] = [_without_commercials(d) for d in release["dependencies"]]
    return view
