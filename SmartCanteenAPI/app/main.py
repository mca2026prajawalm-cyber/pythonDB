
from fastapi import FastAPI

from app.routes.menu_routes import router as menu_router
from app.routes.order_routes import router as order_router
from app.storage.json_storage import initialize_storage

initialize_storage()

app = FastAPI(
    title="Smart Canteen Ordering and Billing API",
    description="A Python FastAPI project for campus canteen management.",
    version="1.0.0"
)

app.include_router(menu_router)
app.include_router(order_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Canteen API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
