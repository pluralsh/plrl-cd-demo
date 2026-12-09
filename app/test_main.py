from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("former_failure_epoch", [0, 3, 6])
def test_ping_returns_pong_at_former_failure_times(former_failure_epoch):
    # These deterministic epochs previously triggered the modulo-three exception.
    with patch("time.time", return_value=former_failure_epoch):
        response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
