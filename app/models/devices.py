from sqlalchemy import Column, Integer, String
from app.db.database import Base

class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    serial = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)