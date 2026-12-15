from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_succeeds_without_failure_injection(monkeypatch):
    monkeypatch.delenv("PING_FAILURE_INJECTION_ENABLED", raising=False)

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.status_code < 500
    assert response.json() == {"pong": True}
