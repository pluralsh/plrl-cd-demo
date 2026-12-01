import time

from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_succeeds_at_previously_failing_timestamp(monkeypatch):
    # This value is divisible by three, triggering the former intentional 500.
    monkeypatch.setattr(time, "time", lambda: 1_700_000_001)

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
