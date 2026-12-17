import time

import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("epoch_second", [0, 3, 6, 1, 2])
def test_ping_always_succeeds(monkeypatch, epoch_second):
    """Cover former modulo-three failure times and ordinary timestamps."""
    monkeypatch.setattr(time, "time", lambda: epoch_second)

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
