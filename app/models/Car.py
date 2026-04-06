from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.Database import Base

class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True)
    marca = Column(String, nullable=False)
    modelo = Column(String, nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"))