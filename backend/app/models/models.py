from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    deliveries = relationship("Delivery", back_populates="warehouse")


class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    vehicle_type = Column(String, nullable=False)
    capacity = Column(Integer, nullable=False)

    routes = relationship("Route", back_populates="driver")


class Delivery(Base):
    __tablename__ = "deliveries"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    address = Column(String, nullable=False)

    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    priority = Column(Integer, default=1)
    status = Column(String, default="Pending")

    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))

    warehouse = relationship("Warehouse", back_populates="deliveries")
    route_stops = relationship("RouteStop", back_populates="delivery")


class Route(Base):
    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)

    driver_id = Column(Integer, ForeignKey("drivers.id"))
    date = Column(String)

    driver = relationship("Driver", back_populates="routes")
    stops = relationship("RouteStop", back_populates="route")


class RouteStop(Base):
    __tablename__ = "route_stops"

    id = Column(Integer, primary_key=True, index=True)

    route_id = Column(Integer, ForeignKey("routes.id"))
    delivery_id = Column(Integer, ForeignKey("deliveries.id"))

    sequence = Column(Integer)
    estimated_time = Column(String)

    route = relationship("Route", back_populates="stops")
    delivery = relationship("Delivery", back_populates="route_stops")