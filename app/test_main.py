from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from . import main

client = TestClient(main.app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("epoch_second", [0, 3, 42, 1, 2])
def test_ping_returns_pong_regardless_of_epoch_second(monkeypatch, epoch_second):
    # Supply both former failure seconds and normal seconds without using the clock.
    monkeypatch.setattr(
        main, "time", SimpleNamespace(time=lambda: epoch_second), raising=False
    )

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
