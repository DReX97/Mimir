from fastapi.testclient import TestClient
from app.main import app

#Create a test client for the application
client = TestClient(app)

#Verify that the health check endpoint works correctly
def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}