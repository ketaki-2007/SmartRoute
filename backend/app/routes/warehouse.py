from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.warehouse import WarehouseCreate, WarehouseResponse
from app.services import warehouse_service

router = APIRouter(
    prefix="/warehouse",
    tags=["Warehouse"]
)


@router.post("/", response_model=WarehouseResponse)
def create_warehouse(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db)
):
    return warehouse_service.create_warehouse(db, warehouse)


@router.get("/", response_model=list[WarehouseResponse])
def get_all_warehouses(
    db: Session = Depends(get_db)
):
    return warehouse_service.get_warehouses(db)