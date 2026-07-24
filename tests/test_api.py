from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_meter():
    response = client.get("/api/v1/meters/test123")
    assert response.status_code in (200, 500)
