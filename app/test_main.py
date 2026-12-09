import time

import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("former_failure_second", [0, 3, 6])
def test_ping_returns_pong_at_former_failure_seconds(monkeypatch, former_failure_second):
    monkeypatch.setattr(time, "time", lambda: former_failure_second)

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
