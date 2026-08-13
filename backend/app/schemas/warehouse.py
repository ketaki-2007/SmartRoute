from pydantic import BaseModel


class WarehouseCreate(BaseModel):
    name: str
    latitude: float
    longitude: float


class WarehouseResponse(WarehouseCreate):
    id: int

    class Config:
        from_attributes = True