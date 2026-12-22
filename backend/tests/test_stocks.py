import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.models.stock import Stock  # noqa: F401


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    engine.dispose()


def test_create_stock(client):
    response = client.post(
        "/stocks",
        json={"ticker": " petr4 ", "name": "Petrobras PN", "market": "B3"},
    )

    assert response.status_code == 201
    data = response.json()
    assert data["ticker"] == "PETR4"
    assert data["name"] == "Petrobras PN"
    assert data["market"] == "B3"
    assert data["is_active"] is True
    assert "id" in data
    assert "created_at" in data


def test_create_duplicate_stock(client):
    body = {"ticker": "PETR4", "name": "Petrobras PN", "market": "B3"}
    client.post("/stocks", json=body)

    response = client.post("/stocks", json=body)

    assert response.status_code == 409


def test_create_stock_invalid_market(client):
    response = client.post(
        "/stocks",
        json={"ticker": "PETR4", "name": "Petrobras PN", "market": "XX"},
    )

    assert response.status_code == 422


def test_list_stocks_empty(client):
    response = client.get("/stocks")

    assert response.status_code == 200
    assert response.json() == []


def test_list_stocks_ordered_by_ticker(client):
    client.post("/stocks", json={"ticker": "VALE3", "name": "Vale ON", "market": "B3"})
    client.post("/stocks", json={"ticker": "AAPL", "name": "Apple", "market": "US"})
    client.post("/stocks", json={"ticker": "PETR4", "name": "Petrobras PN", "market": "B3"})

    response = client.get("/stocks")

    assert response.status_code == 200
    assert [s["ticker"] for s in response.json()] == ["AAPL", "PETR4", "VALE3"]