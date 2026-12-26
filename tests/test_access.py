COMMERCIAL_FIELDS = {"budget_inr", "cost_inr"}


def commercial_fields_in(value) -> set[str]:
    """Finds commercial fields at any depth of a response."""
    if isinstance(value, dict):
        found = COMMERCIAL_FIELDS & value.keys()
        return found.union(*(commercial_fields_in(v) for v in value.values()))
    if isinstance(value, list):
        return set().union(*(commercial_fields_in(v) for v in value))
    return set()


def test_vendor_never_sees_commercial_fields(get):
    assert commercial_fields_in(get("/api/releases", user="northline").json()) == set()
    assert commercial_fields_in(get("/api/releases/REL-1", user="northline").json()) == set()


def test_program_manager_sees_commercial_fields(get):
    assert commercial_fields_in(get("/api/releases").json()) == COMMERCIAL_FIELDS
