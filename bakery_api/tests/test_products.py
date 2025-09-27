import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app
from app.database import Base
from app.routers.productos import get_db

# Base de datos de prueba en memoria
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Crear tablas de prueba
Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

# Limpiar base de datos antes de cada test
@pytest.fixture(autouse=True)
def clean_db():
    # Limpiar antes del test
    db = TestingSessionLocal()
    db.execute(text("DELETE FROM productos"))
    db.commit()
    db.close()
    yield
    # Limpiar después del test
    db = TestingSessionLocal()
    db.execute(text("DELETE FROM productos"))
    db.commit()
    db.close()

def test_create_producto():
    """Test crear un producto válido"""
    response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 1.25,
            "stock": 120,
            "disponible": True
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Pan Francés"
    assert data["sku"] == "PAN-0001"
    assert data["categoria"] == "Pan"
    assert data["precio_unitario"] == 1.25
    assert data["stock"] == 120
    assert data["disponible"] == True
    assert "id" in data
    assert "fecha_registro" in data

def test_create_producto_sku_duplicado():
    """Test crear producto con SKU duplicado debe fallar"""
    # Crear primer producto
    client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 1.25,
            "stock": 120
        },
    )
    
    # Intentar crear segundo producto con mismo SKU
    response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Otro Pan",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 2.00,
            "stock": 50
        },
    )
    assert response.status_code == 400
    assert "SKU ya registrado" in response.json()["detail"]

def test_create_producto_categoria_invalida():
    """Test crear producto con categoría inválida debe fallar"""
    response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Producto Test",
            "sku": "TEST-001",
            "categoria": "Categoria Invalida",
            "precio_unitario": 1.00,
            "stock": 10
        },
    )
    assert response.status_code == 422

def test_create_producto_precio_invalido():
    """Test crear producto con precio inválido debe fallar"""
    response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Producto Test",
            "sku": "TEST-001",
            "categoria": "Pan",
            "precio_unitario": -1.00,
            "stock": 10
        },
    )
    assert response.status_code == 422

def test_read_productos():
    """Test listar productos"""
    # Crear algunos productos
    client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Pan Francés",
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": 1.25,
            "stock": 120
        },
    )
    client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Croissant",
            "sku": "PAS-0101",
            "categoria": "Pastelería",
            "precio_unitario": 2.75,
            "stock": 60
        },
    )
    
    response = client.get("/api/v1/productos/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2

def test_read_producto_by_id():
    """Test obtener producto por ID"""
    # Crear producto
    create_response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Pan Integral",
            "sku": "PAN-0002",
            "categoria": "Pan",
            "precio_unitario": 1.50,
            "stock": 80
        },
    )
    producto_id = create_response.json()["id"]
    
    # Obtener producto por ID
    response = client.get(f"/api/v1/productos/{producto_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Pan Integral"
    assert data["sku"] == "PAN-0002"
    assert data["id"] == producto_id

def test_read_producto_not_found():
    """Test obtener producto inexistente debe retornar 404"""
    response = client.get("/api/v1/productos/999")
    assert response.status_code == 404
    assert "Producto no encontrado" in response.json()["detail"]

def test_update_producto():
    """Test actualizar producto"""
    # Crear producto
    create_response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Muffin",
            "sku": "PAS-0201",
            "categoria": "Pastelería",
            "precio_unitario": 3.00,
            "stock": 40
        },
    )
    producto_id = create_response.json()["id"]
    
    # Actualizar producto
    response = client.put(
        f"/api/v1/productos/{producto_id}",
        json={
            "nombre": "Muffin de Chocolate",
            "precio_unitario": 3.50,
            "stock": 35
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Muffin de Chocolate"
    assert data["precio_unitario"] == 3.50
    assert data["stock"] == 35
    assert data["sku"] == "PAS-0201"  # No cambió
    assert data["categoria"] == "Pastelería"  # No cambió

def test_update_producto_not_found():
    """Test actualizar producto inexistente debe retornar 404"""
    response = client.put(
        "/api/v1/productos/999",
        json={"nombre": "Producto Actualizado"},
    )
    assert response.status_code == 404
    assert "Producto no encontrado" in response.json()["detail"]

def test_delete_producto():
    """Test eliminar producto"""
    # Crear producto
    create_response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Café",
            "sku": "BEB-0001",
            "categoria": "Bebidas",
            "precio_unitario": 2.50,
            "stock": 100
        },
    )
    producto_id = create_response.json()["id"]
    
    # Eliminar producto
    response = client.delete(f"/api/v1/productos/{producto_id}")
    assert response.status_code == 200
    
    # Verificar que ya no existe
    response = client.get(f"/api/v1/productos/{producto_id}")
    assert response.status_code == 404

def test_delete_producto_not_found():
    """Test eliminar producto inexistente debe retornar 404"""
    response = client.delete("/api/v1/productos/999")
    assert response.status_code == 404
    assert "Producto no encontrado" in response.json()["detail"]

def test_validaciones_categorias():
    """Test que solo acepta las categorías válidas"""
    categorias_validas = ["Pan", "Pastelería", "Bebidas", "Otros"]
    
    for i, categoria in enumerate(categorias_validas):
        response = client.post(
            "/api/v1/productos/",
            json={
                "nombre": f"Producto {categoria}",
                "sku": f"TEST-{i:03d}",
                "categoria": categoria,
                "precio_unitario": 1.00,
                "stock": 10
            },
        )
        assert response.status_code == 200
        assert response.json()["categoria"] == categoria

def test_validacion_stock_negativo():
    """Test que no acepta stock negativo"""
    response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": "Producto Test",
            "sku": "TEST-001",
            "categoria": "Pan",
            "precio_unitario": 1.00,
            "stock": -5
        },
    )
    assert response.status_code == 422

def test_validacion_nombre_largo():
    """Test que no acepta nombres muy largos"""
    nombre_largo = "a" * 151  # Más de 150 caracteres
    response = client.post(
        "/api/v1/productos/",
        json={
            "nombre": nombre_largo,
            "sku": "TEST-001",
            "categoria": "Pan",
            "precio_unitario": 1.00,
            "stock": 10
        },
    )
    assert response.status_code == 422
