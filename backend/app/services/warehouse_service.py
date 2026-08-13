from sqlalchemy.orm import Session

from app.models.models import Warehouse
from app.schemas.warehouse import WarehouseCreate


def create_warehouse(db: Session, warehouse: WarehouseCreate):
    db_warehouse = Warehouse(
        name=warehouse.name,
        latitude=warehouse.latitude,
        longitude=warehouse.longitude
    )

    db.add(db_warehouse)
    db.commit()
    db.refresh(db_warehouse)

    return db_warehouse


def get_warehouses(db: Session):
    return db.query(Warehouse).all()