

from decimal import Decimal, ROUND_HALF_UP


TAX_RATE = Decimal("0.05")
DISCOUNT_RATE = Decimal("0.10")
DISCOUNT_THRESHOLD = Decimal("500.00")


def money(value):
    """Round monetary values to two decimal places."""
    return value.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def calculate_bill(order_items, menu_items):
    """Calculate subtotal, tax, discount and final bill."""

    menu_lookup = {
        item["item_id"]: item
        for item in menu_items
    }

    subtotal = Decimal("0.00")
    bill_items = []

    for order_item in order_items:
        item_id = order_item["item_id"]
        quantity = order_item["quantity"]

        if quantity < 1:
            raise ValueError("Quantity must be at least 1.")

        if item_id not in menu_lookup:
            raise ValueError(f"Unknown menu item: {item_id}")

        menu_item = menu_lookup[item_id]

        if not menu_item["available"]:
            raise ValueError(f"Item {item_id} is unavailable.")

        price = Decimal(str(menu_item["price"]))

        if price <= 0:
            raise ValueError(f"Invalid price for {item_id}.")

        line_total = money(price * quantity)
        subtotal += line_total

        bill_items.append({
            "item_id": item_id,
            "name": menu_item["name"],
            "quantity": quantity,
            "unit_price": money(price),
            "line_total": line_total
        })

    subtotal = money(subtotal)

    tax = money(subtotal * TAX_RATE)

    if subtotal >= DISCOUNT_THRESHOLD:
        discount = money(subtotal * DISCOUNT_RATE)
    else:
        discount = Decimal("0.00")

    total = money(subtotal + tax - discount)

    return {
        "items": bill_items,
        "subtotal": subtotal,
        "tax_rate": "5%",
        "tax": tax,
        "discount_rate": "10% if subtotal >= 500",
        "discount": discount,
        "total": total
    }
