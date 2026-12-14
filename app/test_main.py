from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("former_failing_epoch_second", [0, 3, 1_734_089_203])
def test_ping_succeeds_at_former_failing_epoch_seconds(former_failing_epoch_second):
    with patch("time.time", return_value=former_failing_epoch_second):
        response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
