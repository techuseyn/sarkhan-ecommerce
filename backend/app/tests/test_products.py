import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

TEST_DB = "sqlite:///./test_sarkhan.db"
engine = create_engine(TEST_DB, connect_args={"check_same_thread": False})
TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_db
Base.metadata.create_all(bind=engine)

client = TestClient(app)


def test_create_product():
    response = client.post("/products/", json={
        "name": "Samsung TV",
        "category": "Electronics",
        "price": 799.99,
        "quantity": 15
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Samsung TV"


def test_get_products():
    response = client.get("/products/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_product():
    create = client.post("/products/", json={
        "name": "Old Product",
        "category": "General",
        "price": 50.0,
        "quantity": 5
    })
    product_id = create.json()["id"]
    response = client.put(f"/products/{product_id}", json={
        "name": "New Product",
        "category": "Updated",
        "price": 75.0,
        "quantity": 10
    })
    assert response.status_code == 200
    assert response.json()["name"] == "New Product"


def test_delete_product():
    create = client.post("/products/", json={
        "name": "To Delete",
        "category": "Test",
        "price": 10.0,
        "quantity": 1
    })
    product_id = create.json()["id"]
    response = client.delete(f"/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Product deleted successfully"
