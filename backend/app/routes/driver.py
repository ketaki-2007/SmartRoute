from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.driver import DriverCreate, DriverResponse
from app.services import driver_service

router = APIRouter(
    prefix="/driver",
    tags=["Driver"]
)


@router.post("/", response_model=DriverResponse)
def create_driver(
    driver: DriverCreate,
    db: Session = Depends(get_db)
):
    return driver_service.create_driver(db, driver)


@router.get("/", response_model=list[DriverResponse])
def get_all_drivers(
    db: Session = Depends(get_db)
):
    return driver_service.get_drivers(db)