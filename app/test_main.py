import pytest
from fastapi.testclient import TestClient

from . import main


@pytest.mark.parametrize("timestamp", [0, 1, 2, 3, 4, 5, 6, 1_700_000_001])
def test_ping_succeeds_when_failure_injection_is_disabled(monkeypatch, timestamp):
    monkeypatch.delenv("PING_FAILURE_INJECTION_ENABLED", raising=False)
    monkeypatch.setattr(main.time, "time", lambda: timestamp)

    response = TestClient(main.app, raise_server_exceptions=False).get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}


def test_ping_failure_injection_is_enabled_explicitly(monkeypatch):
    monkeypatch.setenv("PING_FAILURE_INJECTION_ENABLED", "true")
    monkeypatch.setattr(main.time, "time", lambda: 3)

    response = TestClient(main.app, raise_server_exceptions=False).get("/ping")

    assert response.status_code == 500


@pytest.mark.parametrize("value", ["false", "True", "1"])
def test_ping_failure_injection_requires_exact_true(monkeypatch, value):
    monkeypatch.setenv("PING_FAILURE_INJECTION_ENABLED", value)
    monkeypatch.setattr(main.time, "time", lambda: 3)

    response = TestClient(main.app, raise_server_exceptions=False).get("/ping")

    assert response.status_code == 200
