from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.delivery import DeliveryCreate, DeliveryResponse
from app.services import delivery_service

router = APIRouter(
    prefix="/delivery",
    tags=["Delivery"]
)


@router.post("/", response_model=DeliveryResponse)
def create_delivery(
    delivery: DeliveryCreate,
    db: Session = Depends(get_db)
):
    return delivery_service.create_delivery(db, delivery)


@router.get("/", response_model=list[DeliveryResponse])
def get_all_deliveries(
    db: Session = Depends(get_db)
):
    return delivery_service.get_deliveries(db)