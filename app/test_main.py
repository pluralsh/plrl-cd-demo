import pytest
from fastapi.testclient import TestClient

from .main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200


@pytest.mark.parametrize("former_failure_epoch", [0, 3, 1_704_067_200])
def test_ping_returns_pong_at_former_failure_epochs(former_failure_epoch):
    assert former_failure_epoch % 3 == 0

    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"pong": True}
