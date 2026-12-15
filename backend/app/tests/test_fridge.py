# Run from the project root: python -m pytest -v
# Check code coverage with: python -m pytest -v --cov=app
# Check lines that are not covered: python -m pytest -v --cov=app --cov-report=term-missing
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine

from db.database import get_session
from app.main import app

FRIDGE = {
    "name": "Hoofdkoelkast",
    "location": "Keuken",
    "expiry_warning_day": str(date.today() + timedelta(days=3)),
}

@pytest.fixture
def client():
    # A fresh, empty database in memory for every test.
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    # Tell the app to use this test database instead of PostgreSQL.
    def get_test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()

def create_fridge(client):
    return client.post("/api/fridges", json=FRIDGE)

def test_get_fridge(client):
    fridge_id = create_fridge(client).json()["id"]
    response = client.get(f"/api/fridges/{fridge_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Hoofdkoelkast"


def test_create_fridge(client):
    created = create_fridge(client)

    assert created.status_code == 201
    fridge = created.json()
    assert fridge["id"] is not None
    assert fridge["name"] == "Hoofdkoelkast"
    assert fridge["location"] == "Keuken"

def test_update_fridge(client):
    created = create_fridge(client)
    fridge_id = created.json()["id"]

    response = client.patch(
        f"/api/fridges/{fridge_id}",
        json={"name": "Bijkeuken",
              "location": "Garage"},
    )

    assert response.status_code == 200
    fridge = response.json()
    assert fridge["id"] == fridge_id
    assert fridge["name"] == "Bijkeuken"
    assert fridge["location"] == "Garage"

def test_delete_fridge(client):
    created = create_fridge(client)
    fridge_id = created.json()["id"]

    delete_response = client.delete(f"/api/fridges/{fridge_id}")

    assert delete_response.status_code == 204
    assert client.get(f"/api/fridges/{fridge_id}").status_code == 404