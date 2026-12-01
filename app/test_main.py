from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_returns_pong_at_formerly_failing_timestamp():
    """A timestamp divisible by three must not turn /ping into a 500."""
    from unittest.mock import patch

    with patch("time.time", return_value=1_704_067_203):
        response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
