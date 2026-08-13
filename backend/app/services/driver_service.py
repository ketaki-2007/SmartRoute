from sqlalchemy.orm import Session

from app.models.models import Driver
from app.schemas.driver import DriverCreate


def create_driver(db: Session, driver: DriverCreate):
    db_driver = Driver(
        name=driver.name,
        vehicle_type=driver.vehicle_type,
        capacity=driver.capacity
    )

    db.add(db_driver)
    db.commit()
    db.refresh(db_driver)

    return db_driver


def get_drivers(db: Session):
    return db.query(Driver).all()