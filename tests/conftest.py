import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("PULSE_TODAY", "2027-01-11")
    return TestClient(app)


@pytest.fixture
def get(client):
    def _get(path: str, user: str = "meera"):
        return client.get(path, headers={"X-User": user})

    return _get
