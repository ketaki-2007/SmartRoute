from pydantic import BaseModel


class DriverCreate(BaseModel):
    name: str
    vehicle_type: str
    capacity: int


class DriverResponse(DriverCreate):
    id: int

    class Config:
        from_attributes = True