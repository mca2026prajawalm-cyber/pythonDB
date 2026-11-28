from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from fastapi import APIRouter, HTTPException, status

from app.models.order import OrderCreate, OrderStatusUpdate
from app.services.billing import calculate_bill
from app.storage.json_storage import load_menu, load_orders, save_orders


router = APIRouter(
    prefix="/orders",
    tags=["Order Management"]
)


def make_json_safe(data):
    """Convert Decimal values into strings for JSON persistence."""
    if isinstance(data, Decimal):
        return str(data)

    if isinstance(data, dict):
        return {
            key: make_json_safe(value)
            for key, value in data.items()
        }

    if isinstance(data, list):
        return [make_json_safe(value) for value in data]

    return data


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_order(order: OrderCreate):
    menu = load_menu()
    orders = load_orders()

    order_items = [
        item.model_dump(mode="json")
        for item in order.items
    ]

    try:
        bill = calculate_bill(order_items, menu)
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        )

    new_order = {
        "order_id": f"ORD-{uuid4().hex[:8].upper()}",
        "customer_name": order.customer_name,
        "items": order_items,
        "status": "pending",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "bill": make_json_safe(bill)
    }

    orders.append(new_order)
    save_orders(orders)

    return {
        "message": "Order created successfully",
        "order": new_order
    }


@router.get("/")
def get_all_orders():
    return load_orders()


@router.get("/{order_id}")
def get_order(order_id: str):
    orders = load_orders()

    for order in orders:
        if order["order_id"] == order_id:
            return order

    raise HTTPException(
        status_code=404,
        detail="Order not found."
    )


@router.patch("/{order_id}/status")
def update_order_status(
    order_id: str,
    update: OrderStatusUpdate
):
    orders = load_orders()

    for order in orders:
        if order["order_id"] == order_id:
            order["status"] = update.status
            save_orders(orders)

            return {
                "message": "Order status updated successfully",
                "order": order
            }

    raise HTTPException(
        status_code=404,
        detail="Order not found."
    )


@router.get("/{order_id}/bill")
def get_order_bill(order_id: str):
    orders = load_orders()

    for order in orders:
        if order["order_id"] == order_id:
            return {
                "order_id": order["order_id"],
                "customer_name": order["customer_name"],
                "bill": order["bill"]
            }

    raise HTTPException(
        status_code=404,
        detail="Order not found."
    )
