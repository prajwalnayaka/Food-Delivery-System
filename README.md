# Food Delivery System

A full-stack food delivery order management system built with FastAPI, SQLite, React, and an auto-generated Python SDK.

## Tech Stack
- **Backend:** FastAPI, SQLAlchemy, SQLite, Pydantic
- **Frontend:** React, Axios
- **SDK:** OpenAPI Generator (Python `food_sdk`)
- **Testing:** Pytest, FastAPI `TestClient`

## Features
- **Restaurant Management:** List currently open restaurants and add new restaurants.
- **Order Placement:** Place orders with client-generated UUID idempotency keys to prevent duplicate orders (`crypto.randomUUID()`).
- **Open For Business Restaurants:** Blocks orders to closed restaurants.
- **Order Cancellation:** Cancel active orders, allowing users to reorder from the same restaurant afterward.
- **Python SDK (`food_sdk`):** Auto-generated client library from the OpenAPI specification for programmatic API access.

## Project Structure
```text
.
├── alembic/              # Directory for database migrations and versions
├── food_sdk/             # Auto-generated Python SDK
├── frontend/             # React application (Axios + single-page UI
├── api_models.py         # Pydantic request/response schemas
├── app.db                # Actual SQLite database file
├── backend.py            # FastAPI application and endpoints
├── database.py           # SQLite engine and session setup
├── db_schemas.py         # SQLAlchemy ORM models (Restaurants, Orders)
├── test_backend.py       # Pytest suite using an isolated in-memory SQLite DB
├── runapplication.bat    # One-click Windows startup script
└── README.md
```

## Quick Start

### Option 1: One-Click Startup (Windows)
Double-click `runapplication.bat` from the project root to launch both servers simultaneously:
- **Backend API & Swagger Docs:** `http://localhost:8000/docs`
- **Frontend App:** `http://localhost:3000`

### Option 2: Manual Setup

**1. Backend**
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy pydantic pytest httpx
pip install -e ./food_sdk
uvicorn backend:app --reload --port 8000
```

**2. Frontend**
```powershell
cd frontend
npm install
npm start
```

## API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/restaurants` | List all open restaurants |
| `POST` | `/restaurants` | Add a new restaurant |
| `GET` | `/orders` | List all orders |
| `POST` | `/orders` | Place a new order (validates open status, idempotency key, and active duplicates) |
| `DELETE` | `/orders/{order_id}` | Cancel an active order |


## Using the SDK
Import Configuration, ApiClient, OrdersApi, and RestaurantsApi from **food_sdk.food_sdk**

Following are methods:

|  Method | Paramater  |  Description |
|---|---|---|
|   cancel_order_by_id| order_id  | Cancel an order by it<br/>respective ID  |
|  list_of_orders |No Parameter   | Returns a list of all the orders place<br/>both active and inactive  |
|   place_order|An object of CreateOrder class<br/>CreateOrder(restaurant_name, user_name, idempotency_key)   | Places a new order into the database  |
| add_restaurant  |An obecjt of CreateRestaurant class<br/>CreateRestaurant(restaurant_name, is_open)   | Adds a new restaurant to the database   |
  | list_of_restaurants   |No Parameter   |Returns the list of all open restaurants   |




## Running Tests
From the project root with your virtual environment activated:
```powershell
pytest -v
```
This runs the backend test suite (`test_backend.py`) against an isolated in-memory SQLite database along with the generated SDK tests.