from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from . import main

client = TestClient(main.app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("former_failure_timestamp", [0, 3, 1_734_473_400])
def test_ping_is_successful_at_former_failure_timestamps(monkeypatch, former_failure_timestamp):
    monkeypatch.setattr(
        main,
        "time",
        SimpleNamespace(time=lambda: former_failure_timestamp),
        raising=False,
    )

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
