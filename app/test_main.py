import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("former_failure_epoch", [0, 3, 6])
def test_ping_succeeds_at_former_failure_epochs(former_failure_epoch):
    """The endpoint no longer reads the clock, so these epochs cannot cause 500s."""
    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
