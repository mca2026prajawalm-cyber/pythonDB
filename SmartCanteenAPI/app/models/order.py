

from typing import Literal
from pydantic import BaseModel, Field


class OrderItem(BaseModel):
    item_id: str = Field(min_length=1)
    quantity: int = Field(ge=1)


class OrderCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    items: list[OrderItem] = Field(min_length=1)


class OrderStatusUpdate(BaseModel):
    status: Literal[
        "pending",
        "preparing",
        "ready",
        "completed",
        "cancelled"
    ]
