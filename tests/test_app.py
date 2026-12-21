
import pytest

from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.is_json

    data = response.get_json()
    assert data["application"] == "Secure Demo API"
    assert data["status"] == "running"


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {
        "status": "healthy"
    }


def test_api_info_endpoint(client):
    response = client.get("/api/info")

    assert response.status_code == 200

    data = response.get_json()
    assert data["name"] == "Secure Demo API"
    assert data["version"] == "1.0.0"
    assert data["environment"] == "development"


def test_unknown_endpoint(client):
    response = client.get("/unknown")

    assert response.status_code == 404

def test_security_headers(client):
    response = client.get("/")

    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Referrer-Policy"] == "no-referrer"
    assert "default-src 'none'" in response.headers["Content-Security-Policy"]


def test_unknown_endpoint_returns_json_error(client):
    response = client.get("/does-not-exist")

    assert response.status_code == 404
    assert response.is_json

    data = response.get_json()
    assert data["error"] == "Not Found"


def test_api_responses_include_security_headers(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.headers["X-Content-Type-Options"] == "nosniff"