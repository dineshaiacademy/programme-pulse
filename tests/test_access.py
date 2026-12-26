COMMERCIAL_FIELDS = {"budget_inr", "cost_inr"}


def commercial_fields_in(releases) -> set[str]:
    """Finds commercial fields on releases and their dependencies."""
    releases = releases if isinstance(releases, list) else [releases]
    found = set()
    for release in releases:
        found |= COMMERCIAL_FIELDS & release.keys()
        for dependency in release["dependencies"]:
            found |= COMMERCIAL_FIELDS & dependency.keys()
    return found


def test_vendor_never_sees_commercial_fields(get):
    assert commercial_fields_in(get("/api/releases", user="northline").json()) == set()
    assert commercial_fields_in(get("/api/releases/REL-1", user="northline").json()) == set()


def test_program_manager_sees_commercial_fields(get):
    assert commercial_fields_in(get("/api/releases").json()) == COMMERCIAL_FIELDS
