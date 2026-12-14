import time

import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("previously_failing_timestamp", [0, 3, 1_734_307_200])
def test_ping_succeeds_at_previously_failing_times(monkeypatch, previously_failing_timestamp):
    monkeypatch.setattr(time, "time", lambda: previously_failing_timestamp)

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
