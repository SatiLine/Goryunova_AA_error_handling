import pytest
from fastapi.testclient import TestClient
from app.main import app
import os

client = TestClient(app, raise_server_exceptions=False)


def test_custom_exception_a():
    response = client.get("/test/a/-5")

    assert response.status_code == 409
    assert "error_type" in response.json()


def test_custom_exception_b():
    response = client.get("/test/b/150")

    assert response.status_code == 404
    assert response.json()["error_type"] in ["CustomExceptionB", "HTTPException"]


def test_validation_error():
    response = client.post(
        "/users/register",
        json={
            "username": "a",
            "age": 17,
            "email": "not-email",
            "password": "short"
        }
    )

    assert response.status_code == 422
    data = response.json()
    assert "errors" in data or "detail" in data


def test_unexpected_error():
    response = client.get("/test/boom")

    assert response.status_code == 500

    data = response.json()

    assert data["error_type"] in [
        "Exception",
        "InternalServerError"
    ]

def test_logs_written():
    log_file = "app.log"

    assert os.path.exists(log_file)

    with open(log_file, "r", encoding="utf-8") as f:
        content = f.read()

    assert "Request error" in content