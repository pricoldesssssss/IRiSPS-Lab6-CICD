
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200


def test_valid_token():
    client = app.test_client()

    response = client.post(
        "/auth",
        json={"token": "lab6-demo-token"}
    )

    assert response.status_code == 200
    assert response.json["authenticated"] is True


def test_invalid_token():
    client = app.test_client()

    response = client.post(
        "/auth",
        json={"token": "wrong-token"}
    )

    assert response.status_code == 401
    assert response.json["authenticated"] is False
