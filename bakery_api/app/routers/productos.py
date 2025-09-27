from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import crud, models, schemas
from ..database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter(
    prefix="/api/v1/productos",
    tags=["productos"],
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Producto)
def create_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    db_producto = crud.get_producto_by_sku(db, sku=producto.sku)
    if db_producto:
        raise HTTPException(status_code=400, detail="SKU ya registrado")
    return crud.create_producto(db=db, producto=producto)

@router.get("/", response_model=List[schemas.Producto])
def read_productos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    productos = crud.get_productos(db, skip=skip, limit=limit)
    return productos

@router.get("/{producto_id}", response_model=schemas.Producto)
def read_producto(producto_id: int, db: Session = Depends(get_db)):
    db_producto = crud.get_producto(db, producto_id=producto_id)
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto

@router.put("/{producto_id}", response_model=schemas.Producto)
def update_producto(producto_id: int, producto: schemas.ProductoUpdate, db: Session = Depends(get_db)):
    # Verificar que el producto existe
    existing_producto = crud.get_producto(db, producto_id=producto_id)
    if existing_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    # Si se está actualizando el SKU, verificar que no esté duplicado
    if producto.sku:
        existing_sku = crud.get_producto_by_sku(db, sku=producto.sku)
        if existing_sku and existing_sku.id != producto_id:
            raise HTTPException(status_code=400, detail="SKU ya registrado")
    
    db_producto = crud.update_producto(db, producto_id=producto_id, producto=producto)
    if db_producto is None:
        raise HTTPException(status_code=400, detail="Error al actualizar producto")
    return db_producto

@router.delete("/{producto_id}", response_model=schemas.Producto)
def delete_producto(producto_id: int, db: Session = Depends(get_db)):
    db_producto = crud.delete_producto(db, producto_id=producto_id)
    if db_producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return db_producto
