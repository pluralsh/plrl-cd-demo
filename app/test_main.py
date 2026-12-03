from fastapi.testclient import TestClient

from . import main

client = TestClient(main.app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_succeeds_when_timestamp_previously_failed(monkeypatch):
    monkeypatch.setattr(main.time, "time", lambda: 3)

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
