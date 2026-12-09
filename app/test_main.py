from fastapi.testclient import TestClient
from unittest.mock import patch

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_succeeds_at_former_failure_timestamp():
    # Timestamps divisible by three previously triggered the intentional 500.
    with patch("time.time", return_value=1_800_000_000):
        response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
