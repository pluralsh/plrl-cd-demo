import time

from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)


def test_ping_succeeds_at_formerly_failing_time(monkeypatch):
    formerly_failing_time = 1_700_000_001
    assert formerly_failing_time % 3 == 0
    monkeypatch.setattr(time, "time", lambda: formerly_failing_time)

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
