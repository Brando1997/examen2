from pydantic import BaseModel, Field, validator
from typing import Optional, Literal
from datetime import datetime

class ProductoBase(BaseModel):
    nombre: str = Field(..., max_length=150, description="Nombre del producto (máximo 150 caracteres)")
    sku: str = Field(..., description="SKU único del producto (ej. PAN-0001)")
    categoria: Literal["Pan", "Pastelería", "Bebidas", "Otros"] = Field(..., description="Categoría del producto")
    precio_unitario: float = Field(..., gt=0, description="Precio unitario mayor a 0 con 2 decimales")
    stock: int = Field(..., ge=0, description="Stock disponible (mayor o igual a 0)")
    disponible: bool = Field(default=True, description="Disponibilidad del producto")
    
    @validator('precio_unitario')
    def validate_precio_unitario(cls, v):
        # Validar que tenga máximo 2 decimales
        if round(v, 2) != v:
            raise ValueError('El precio debe tener máximo 2 decimales')
        return v
    
    @validator('sku')
    def validate_sku_format(cls, v):
        # Validar formato básico del SKU
        if not v or len(v.strip()) == 0:
            raise ValueError('SKU no puede estar vacío')
        return v.strip().upper()

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = Field(None, max_length=150, description="Nombre del producto (máximo 150 caracteres)")
    sku: Optional[str] = Field(None, description="SKU único del producto")
    categoria: Optional[Literal["Pan", "Pastelería", "Bebidas", "Otros"]] = Field(None, description="Categoría del producto")
    precio_unitario: Optional[float] = Field(None, gt=0, description="Precio unitario mayor a 0")
    stock: Optional[int] = Field(None, ge=0, description="Stock disponible")
    disponible: Optional[bool] = Field(None, description="Disponibilidad del producto")
    
    @validator('precio_unitario')
    def validate_precio_unitario(cls, v):
        if v is not None and round(v, 2) != v:
            raise ValueError('El precio debe tener máximo 2 decimales')
        return v
    
    @validator('sku')
    def validate_sku_format(cls, v):
        if v is not None and (not v or len(v.strip()) == 0):
            raise ValueError('SKU no puede estar vacío')
        return v.strip().upper() if v else v

class Producto(ProductoBase):
    id: int
    fecha_registro: datetime
    fecha_actualizacion: Optional[datetime] = None

    class Config:
        from_attributes = True
