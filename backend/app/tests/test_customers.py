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


def test_register_success():
    response = client.post("/customers/register", json={
        "username": "sarkhan_test",
        "email": "sarkhan@test.com",
        "password": "pass123"
    })
    assert response.status_code == 200
    assert response.json()["message"] == "Customer registered successfully"


def test_register_duplicate():
    client.post("/customers/register", json={
        "username": "dup_sarkhan",
        "email": "dup@test.com",
        "password": "pass123"
    })
    response = client.post("/customers/register", json={
        "username": "dup_sarkhan",
        "email": "dup2@test.com",
        "password": "pass123"
    })
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]


def test_login_success():
    client.post("/customers/register", json={
        "username": "sarkhan_login",
        "email": "login@test.com",
        "password": "mypass"
    })
    response = client.post("/customers/login", json={
        "username": "sarkhan_login",
        "password": "mypass"
    })
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password():
    client.post("/customers/register", json={
        "username": "sarkhan_wrong",
        "email": "wrong@test.com",
        "password": "rightpass"
    })
    response = client.post("/customers/login", json={
        "username": "sarkhan_wrong",
        "password": "wrongpass"
    })
    assert response.status_code == 401


def test_login_unknown_user():
    response = client.post("/customers/login", json={
        "username": "nobody",
        "password": "nopass"
    })
    assert response.status_code == 401
