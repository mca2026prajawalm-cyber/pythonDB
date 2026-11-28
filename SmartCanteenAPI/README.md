# Smart Canteen Ordering and Billing API

## Project Overview

Smart Canteen Ordering and Billing API is a Python REST API developed using FastAPI. It helps a campus canteen manage menu items, customer orders, order statuses, and bills.

This is an educational prototype that uses local JSON files for data persistence.

## Technologies Used

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX
- JSON

## Features

### Menu Management
- Create menu items.
- View all menu items.
- Retrieve menu items by ID.
- Update menu items.
- Delete menu items.
- Prevent duplicate menu IDs.
- Validate menu prices.

### Order Management
- Create customer orders.
- View all orders.
- Retrieve orders by ID.
- Update order status.
- Validate order quantities.
- Check menu item availability.

### Billing
- Calculate order subtotal.
- Calculate tax.
- Apply discounts based on the configured threshold.
- Retrieve order bills.

## Billing Rules

The application uses illustrative prototype assumptions:

- Tax rate: 5%.
- Discount rate: 10%.
- Discount threshold: Subtotal of ₹500 or more.

Example:
- Subtotal: ₹550.00
- Tax: ₹27.50
- Discount: ₹55.00
- Final total: ₹522.50

These are project assumptions, not official tax rates or legal tax advice.


## Installation and Setup

Prerequisites:
- Python 3.12 or compatible version
- pip

Create a virtual environment:

    python3 -m venv .venv

Activate it on macOS/Linux:

    source .venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt

## Run the Application

Start the server:

    uvicorn app.main:app --reload

- API base URL: http://127.0.0.1:8000
- Swagger documentation: http://127.0.0.1:8000/docs
- ReDoc documentation: http://127.0.0.1:8000/redoc
- Health check: http://127.0.0.1:8000/health

## API Endpoints

### General

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |

### Menu Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/menu/` | Create menu item |
| GET | `/menu/` | List menu items |
| GET | `/menu/{item_id}` | Retrieve menu item |
| PUT | `/menu/{item_id}` | Update menu item |
| DELETE | `/menu/{item_id}` | Delete menu item |

### Order Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/orders/` | Create order |
| GET | `/orders/` | List orders |
| GET | `/orders/{order_id}` | Retrieve order |
| PATCH | `/orders/{order_id}/status` | Update order status |
| GET | `/orders/{order_id}/bill` | Retrieve bill |

## Sample API Requests

Create a menu item using POST `/menu/`:

    {
      "item_id": "M001",
      "name": "Veg Burger",
      "price": 120,
      "available": true
    }

Create an order using POST `/orders/`:

    {
      "customer_name": "Test Customer",
      "items": [
        {
          "item_id": "M001",
          "quantity": 2
        }
      ]
    }

Update order status using PATCH `/orders/{order_id}/status`:

    {
      "status": "preparing"
    }

Supported statuses: pending, preparing, ready, completed, cancelled.


## JSON Data Persistence

The application stores data in:
- `data/menu.json` — menu records.
- `data/orders.json` — customer orders and bills.

The storage module creates missing files and saves updates through a temporary file followed by `os.replace()`.

Malformed JSON raises an error instead of silently replacing existing data.

Order persistence was manually tested by restarting the API server and retrieving previously created orders.

### Limitations of JSON Storage

1. Concurrent writers can overwrite each other's updates.
2. JSON does not provide database transactions or rollback.
3. Reading and rewriting entire files becomes inefficient for large datasets.
4. There is no built-in multi-process record locking.
5. Complex searches require application-level processing.

A production application should use a database such as PostgreSQL or MySQL.

## Validation and HTTP Status Codes

Pydantic validates request fields, data types, string lengths, prices, and quantities.

Custom Python code handles business rules such as menu availability, duplicate IDs, and bill calculations.

| HTTP Status | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 400 | Business-rule error |
| 404 | Resource not found |
| 409 | Duplicate menu item ID |
| 422 | Request validation error |

HTTP 201 means a resource was created. It does not mean payment was completed.

## Automated Testing

The project uses Pytest and FastAPI TestClient.

Run tests:

    python -m pytest -v

Eight automated tests currently cover:

1. Menu item creation.
2. Menu item retrieval.
3. Negative menu price rejection.
4. Order creation and bill calculation.
5. Invalid quantity rejection.
6. Missing order handling.
7. JSON persistence.
8. Order status updates.

Latest development test result: 8 passed.

## FastAPI/Pydantic Features vs Custom Logic

| Feature | Implementation |
|---|---|
| API routing | FastAPI |
| Swagger documentation | FastAPI |
| Request validation | Pydantic |
| HTTP status handling | FastAPI and custom code |
| Menu and order business rules | Custom Python |
| Bill calculation | Custom Python |
| JSON persistence | Custom Python |
| Atomic file replacement | Python os.replace() |
| Automated testing | Pytest and TestClient |

FastAPI does not automatically calculate bills or provide this application's custom JSON persistence.

## Scope and Limitations

This is a local educational prototype. It calculates bills but does not connect to a payment gateway or process real payments.

Authentication, authorization, production-grade security, and concurrent database transactions are outside the current implementation scope.

## Conclusion

The project demonstrates REST API development, CRUD operations, data validation, order management, billing calculations, JSON persistence, and automated API testing using Python and FastAPI.
