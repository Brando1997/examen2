from fastapi import FastAPI
from .routers import productos
from .database import engine, Base
import os

app = FastAPI(title="Sistema de Gestión de Productos - Panadería", version="1.0")

# Si quieres crear tablas automáticamente (solo para dev rápido). En producción usa Alembic.
# Base.metadata.create_all(bind=engine)

app.include_router(productos.router)

# Root simple
@app.get("/")
def read_root():
    return {"message": "API de productos - ver /docs para la documentación"}

