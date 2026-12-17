from unittest.mock import patch

from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_always_succeeds():
    for _ in range(3):
        response = client.get("/ping")
        assert response.status_code == 200
        assert response.json() == {"pong": True}

    with patch("time.time", return_value=3):
        response = client.get("/ping")
        assert response.status_code == 200
        assert response.json() == {"pong": True}
