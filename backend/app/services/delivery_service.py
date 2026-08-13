from sqlalchemy.orm import Session

from app.models.models import Delivery
from app.schemas.delivery import DeliveryCreate


def create_delivery(db: Session, delivery: DeliveryCreate):
    db_delivery = Delivery(
        customer_name=delivery.customer_name,
        address=delivery.address,
        latitude=delivery.latitude,
        longitude=delivery.longitude,
        priority=delivery.priority,
        warehouse_id=delivery.warehouse_id,
        status="Pending"
    )

    db.add(db_delivery)
    db.commit()
    db.refresh(db_delivery)

    return db_delivery


def get_deliveries(db: Session):
    return db.query(Delivery).all()