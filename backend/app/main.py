from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import models

from app.routes import warehouse, driver, delivery

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SmartRoute API",
    description="Backend API for SmartRoute Delivery Optimization",
    version="1.0.0"
)

# Register routers
app.include_router(warehouse.router)
app.include_router(driver.router)
app.include_router(delivery.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to SmartRoute API 🚚"
    }


@app.get("/addresses")
def get_addresses(db: Session = Depends(get_db)):
    return {
        "message": "Database connected successfully!"
    }