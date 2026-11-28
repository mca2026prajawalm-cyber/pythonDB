import json

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.storage import json_storage


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Use temporary JSON files instead of real project data.
    menu_file = tmp_path / "menu.json"
    orders_file = tmp_path / "orders.json"

    monkeypatch.setattr(json_storage, "DATA_DIR", tmp_path)
    monkeypatch.setattr(json_storage, "MENU_FILE", menu_file)
    monkeypatch.setattr(json_storage, "ORDERS_FILE", orders_file)

    menu_file.write_text("[]", encoding="utf-8")
    orders_file.write_text("[]", encoding="utf-8")

    return TestClient(app)


def add_sample_menu_item(client):
    return client.post(
        "/menu/",
        json={
            "item_id": "M001",
            "name": "Veg Burger",
            "price": 120,
            "available": True
        }
    )


def test_create_menu_item(client):
    response = add_sample_menu_item(client)

    assert response.status_code == 201
    assert response.json()["item"]["item_id"] == "M001"


def test_get_menu_item(client):
    add_sample_menu_item(client)

    response = client.get("/menu/M001")

    assert response.status_code == 200
    assert response.json()["name"] == "Veg Burger"


def test_negative_menu_price_rejected(client):
    response = client.post(
        "/menu/",
        json={
            "item_id": "M002",
            "name": "Pizza",
            "price": -50,
            "available": True
        }
    )

    assert response.status_code == 422


def test_create_order_and_calculate_bill(client):
    add_sample_menu_item(client)

    response = client.post(
        "/orders/",
        json={
            "customer_name": "Test Customer",
            "items": [
                {"item_id": "M001", "quantity": 2}
            ]
        }
    )

    assert response.status_code == 201

    order = response.json()["order"]

    assert order["status"] == "pending"
    assert order["bill"]["subtotal"] == "240.00"
    assert order["bill"]["tax"] == "12.00"
    assert order["bill"]["total"] == "252.00"


def test_invalid_quantity_rejected(client):
    add_sample_menu_item(client)

    response = client.post(
        "/orders/",
        json={
            "customer_name": "Test Customer",
            "items": [
                {"item_id": "M001", "quantity": -2}
            ]
        }
    )

    assert response.status_code == 422


def test_missing_order_returns_404(client):
    response = client.get("/orders/ORD-DOESNOTEXIST")

    assert response.status_code == 404


def test_order_is_saved_in_json(client, tmp_path):
    add_sample_menu_item(client)

    response = client.post(
        "/orders/",
        json={
            "customer_name": "Test Customer",
            "items": [
                {"item_id": "M001", "quantity": 1}
            ]
        }
    )

    assert response.status_code == 201

    saved_orders = json.loads(
        (tmp_path / "orders.json").read_text(encoding="utf-8")
    )

    assert len(saved_orders) == 1
    assert saved_orders[0]["customer_name"] == "Test Customer"


def test_update_order_status(client):
    add_sample_menu_item(client)

    created = client.post(
        "/orders/",
        json={
            "customer_name": "Test Customer",
            "items": [
                {"item_id": "M001", "quantity": 1}
            ]
        }
    )

    order_id = created.json()["order"]["order_id"]

    response = client.patch(
        f"/orders/{order_id}/status",
        json={"status": "preparing"}
    )

    assert response.status_code == 200
    assert response.json()["order"]["status"] == "preparing"
