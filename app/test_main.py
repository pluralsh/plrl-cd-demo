import time

from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_succeeds_during_previously_failing_clock_second(monkeypatch):
    """A timestamp divisible by three used to make /ping raise a 500."""
    monkeypatch.setattr(time, "time", lambda: 3)

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
