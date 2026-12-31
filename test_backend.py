import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend import app
from database import get_db
from db_schemas import Restaurants

# Isolated in-memory SQLite DB for tests
SQLALCHEMY_TEST_URL = "sqlite://"
engine = create_engine(
    SQLALCHEMY_TEST_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessions = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessions()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_db():
    """Fresh tables before every test."""
    Restaurants.metadata.drop_all(bind=engine)
    Restaurants.metadata.create_all(bind=engine)
    yield


def test_add_and_list_open_restaurants():
    res1 = client.post("/restaurants", json={"restaurant_name": "KFC", "is_open": True})
    assert res1.status_code == 201
    assert res1.json()["restaurant_name"] == "KFC"

    res2 = client.post("/restaurants", json={"restaurant_name": "Closed Cafe", "is_open": False})
    assert res2.status_code == 201

    list_res = client.get("/restaurants")
    assert list_res.status_code == 200
    names = [r["restaurant_name"] for r in list_res.json()["available_restaurants"]]
    assert "KFC" in names
    assert "Closed Cafe" not in names


def test_place_order_success():
    rest = client.post("/restaurants", json={"restaurant_name": "Taco Bell", "is_open": True}).json()
    res = client.post(
        "/orders",
        json={
            "restaurant_id": rest["id"],
            "user_name": "Arthur Morgan",
            "idempotency_key": "test-key-1",
        },
    )
    assert res.status_code == 201
    data = res.json()
    assert data["restaurant_name"] == "Taco Bell"
    assert data["user_name"] == "Arthur Morgan"
    assert data["is_active"] is True


def test_block_closed_restaurant_order():
    rest = client.post("/restaurants", json={"restaurant_name": "Burger King", "is_open": False}).json()
    res = client.post(
        "/orders",
        json={
            "restaurant_id": rest["id"],
            "user_name": "Kratos",
            "idempotency_key": "test-key-2",
        },
    )
    assert res.status_code == 409


def test_block_duplicate_active_order():
    rest = client.post("/restaurants", json={"restaurant_name": "Popeye's", "is_open": True}).json()
    first = client.post(
        "/orders",
        json={
            "restaurant_id": rest["id"],
            "user_name": "Kratos",
            "idempotency_key": "test-key-3a",
        },
    )
    assert first.status_code == 201

    second = client.post(
        "/orders",
        json={
            "restaurant_id": rest["id"],
            "user_name": "Kratos",
            "idempotency_key": "test-key-3b",
        },
    )
    assert second.status_code == 409


def test_cancel_order_and_reorder():
    rest = client.post("/restaurants", json={"restaurant_name": "KFC", "is_open": True}).json()
    order = client.post(
        "/orders",
        json={
            "restaurant_id": rest["id"],
            "user_name": "Kratos",
            "idempotency_key": "test-key-4a",
        },
    ).json()

    cancel_res = client.delete(f"/orders/{order['order_id']}")
    assert cancel_res.status_code == 200
    assert cancel_res.json()["is_active"] is False

    # Should be allowed to order again after cancelling
    reorder_res = client.post(
        "/orders",
        json={
            "restaurant_id": rest["id"],
            "user_name": "Kratos",
            "idempotency_key": "test-key-4b",
        },
    )
    assert reorder_res.status_code == 201


def test_cancel_nonexistent_order():
    res = client.delete("/orders/99999")
    assert res.status_code == 404