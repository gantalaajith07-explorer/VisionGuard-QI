from fastapi.testclient import TestClient

from app.api.main import app


def test_status_includes_model_health_and_security_headers():
    response = TestClient(app).get("/status")

    assert response.status_code == 200
    assert response.json()["product"] == "VisionGuard QI"
    assert "model_exists" in response.json()
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"


def test_health_includes_model_and_database_checks():
    response = TestClient(app).get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert "database_exists" in payload
    assert "model_exists" in payload
