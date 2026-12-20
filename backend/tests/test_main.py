from fastapi.testclient import TestClient

from app.main import app

from app.db.session import get_db

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Stock Radar API está funcionando!",
        "status": "online",
    }


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "application": "Stock Radar",
    }

class FakeSession:
    def execute(self, *args, **kwargs):
        return None


def test_health_check_db():
    app.dependency_overrides[get_db] = lambda: FakeSession()
    try:
        response = client.get("/health/db")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "database": "connected",
    }