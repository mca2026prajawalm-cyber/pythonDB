

from decimal import Decimal
from pydantic import BaseModel, Field


class MenuItemCreate(BaseModel):
    item_id: str = Field(min_length=1, max_length=20)
    name: str = Field(min_length=2, max_length=100)
    price: Decimal = Field(
        gt=0,
        max_digits=8,
        decimal_places=2
    )
    available: bool = True


class MenuItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    price: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=8,
        decimal_places=2
    )
    available: bool | None = None
