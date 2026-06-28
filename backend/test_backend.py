import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    
def test_analytics_anomaly():
    response = client.post("/analytics/predict_anomaly", params={"speed": 1.5, "vibration": 0.2, "temp": 35.0, "noise": 0.05})
    assert response.status_code == 200
    assert "is_anomaly" in response.json()
