
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_users():
    client = app.test_client()
    response = client.get("/users")

    assert response.status_code == 200
    assert len(response.json) == 2


def test_get_existing_user():
    client = app.test_client()
    response = client.get("/users/1")

    assert response.status_code == 200
    assert response.json["name"] == "Anna"


def test_get_missing_user():
    client = app.test_client()
    response = client.get("/users/999")

    assert response.status_code == 404
