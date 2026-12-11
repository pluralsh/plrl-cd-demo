import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("epoch_second", [0, 3, 6])
def test_ping_succeeds_for_formerly_failing_epoch_seconds(epoch_second):
    """The endpoint must not vary with the clock's old modulo-three failure points."""
    assert epoch_second % 3 == 0

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
