from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, func
from sqlalchemy.sql import func
from .database import Base

class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), nullable=False)
    sku = Column(String, unique=True, index=True, nullable=False)
    categoria = Column(String, nullable=False)
    precio_unitario = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    disponible = Column(Boolean, default=True)
    fecha_registro = Column(DateTime(timezone=True), server_default=func.now())
    fecha_actualizacion = Column(DateTime(timezone=True), onupdate=func.now())
