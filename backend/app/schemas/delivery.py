from pydantic import BaseModel


class DeliveryCreate(BaseModel):
    customer_name: str
    address: str
    latitude: float
    longitude: float
    priority: int
    warehouse_id: int


class DeliveryResponse(DeliveryCreate):
    id: int
    status: str

    class Config:
        from_attributes = True