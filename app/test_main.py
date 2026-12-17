from unittest.mock import patch

from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_returns_success_during_former_failure_intervals():
    for former_failure_timestamp in (0, 3, 6):
        with patch("time.time", return_value=former_failure_timestamp):
            response = client.get("/ping")

            assert response.status_code == 200
            assert response.json() == {"pong": True}
