from sqlalchemy import Column, Integer, Float, ForeignKey
from app.db.database import Base

class Telemetry(Base):
    __tablename__ = "telemetry"

    id = Column(Integer, primary_key=True, index=True)
    temperature = Column(Float)
    humidity = Column(Float)

    device_id = Column(Integer, ForeignKey("devices.id"))