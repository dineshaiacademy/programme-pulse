def test_lists_every_release(get):
    response = get("/api/releases")
    assert response.status_code == 200
    assert [r["id"] for r in response.json()] == ["REL-1", "REL-2", "REL-3", "REL-4"]


def test_release_detail_includes_dependencies(get):
    release = get("/api/releases/REL-2").json()
    assert release["dependencies"][0]["team"] == "Identity"


def test_unknown_release_is_404(get):
    assert get("/api/releases/REL-99").status_code == 404


def test_unknown_user_is_401(get):
    assert get("/api/releases", user="nobody").status_code == 401


def test_home_page_and_health(client):
    assert "Programme Pulse" in client.get("/").text
    assert client.get("/api/health").json() == {"status": "ok", "today": "2027-01-11"}
