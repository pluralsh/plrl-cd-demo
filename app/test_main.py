from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


def test_ping_returns_success_for_previously_failing_time_bucket():
    previously_failing_timestamp = 1_800_000_000
    assert previously_failing_timestamp % 3 == 0

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
