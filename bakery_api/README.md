# Sistema de Gestión de Productos de Panadería - API CRUD

API REST desarrollada con FastAPI para gestionar el catálogo de productos de una panadería. Utiliza PostgreSQL como base de datos, SQLAlchemy como ORM y Alembic para migraciones.

## Características

- ✅ API REST con FastAPI
- ✅ Base de datos PostgreSQL
- ✅ ORM con SQLAlchemy
- ✅ Migraciones con Alembic
- ✅ Operaciones CRUD completas
- ✅ Validaciones de datos con Pydantic
- ✅ Tests automatizados con Pytest
- ✅ Docker y Docker Compose
- ✅ Documentación automática con Swagger
- ✅ Makefile para comandos comunes

## Modelo de Datos

### Entidad: Producto

| Campo | Tipo | Descripción | Validaciones |
|-------|------|-------------|--------------|
| `id` | Integer | Identificador único (autoincremental) | Primary Key |
| `nombre` | String(150) | Nombre del producto | Obligatorio, máximo 150 caracteres |
| `sku` | String | Código único del producto | Único, obligatorio (ej. PAN-0001) |
| `categoria` | String | Categoría del producto | "Pan", "Pastelería", "Bebidas", "Otros" |
| `precio_unitario` | Float | Precio del producto | > 0, máximo 2 decimales |
| `stock` | Integer | Cantidad disponible | >= 0 |
| `disponible` | Boolean | Disponibilidad | Por defecto: true |
| `fecha_registro` | DateTime | Fecha de creación | Automático (NOW) |
| `fecha_actualizacion` | DateTime | Fecha de última actualización | Automático en update |

## Endpoints de la API

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/api/v1/productos/` | Crear producto |
| `GET` | `/api/v1/productos/` | Listar todos los productos |
| `GET` | `/api/v1/productos/{id}` | Consultar producto por ID |
| `PUT` | `/api/v1/productos/{id}` | Actualizar producto |
| `DELETE` | `/api/v1/productos/{id}` | Eliminar producto |

## Instalación y Uso

### Prerrequisitos

- Docker y Docker Compose
- Python 3.11+ (para desarrollo local)

### Usando Docker (Recomendado)

1. **Clonar el repositorio**
   ```bash
   git clone <repository-url>
   cd bakery_api
   ```

2. **Construir y ejecutar con Docker Compose**
   ```bash
   make build
   make up
   ```

3. **Ejecutar migraciones**
   ```bash
   make migrate
   ```

4. **Acceder a la API**
   - API: http://localhost:8000
   - Documentación Swagger: http://localhost:8000/docs
   - Documentación ReDoc: http://localhost:8000/redoc

### Comandos del Makefile

```bash
make build          # Construir imágenes Docker
make up             # Levantar servicios
make down           # Detener servicios
make makemigrations # Crear nueva migración
make migrate        # Aplicar migraciones
make test           # Ejecutar tests
```

### Desarrollo Local

1. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configurar base de datos**
   ```bash
   # Copiar archivo de configuración
   cp .env.example .env
   # Editar .env con tu configuración de BD
   ```

3. **Ejecutar migraciones**
   ```bash
   alembic upgrade head
   ```

4. **Ejecutar servidor de desarrollo**
   ```bash
   uvicorn app.main:app --reload
   ```

## Ejemplos de Uso

### Crear un producto

```bash
curl -X POST "http://localhost:8000/api/v1/productos/" \
     -H "Content-Type: application/json" \
     -d '{
       "nombre": "Pan Francés",
       "sku": "PAN-0001",
       "categoria": "Pan",
       "precio_unitario": 1.25,
       "stock": 120,
       "disponible": true
     }'
```

### Listar productos

```bash
curl -X GET "http://localhost:8000/api/v1/productos/"
```

### Obtener producto por ID

```bash
curl -X GET "http://localhost:8000/api/v1/productos/1"
```

### Actualizar producto

```bash
curl -X PUT "http://localhost:8000/api/v1/productos/1" \
     -H "Content-Type: application/json" \
     -d '{
       "precio_unitario": 1.50,
       "stock": 100
     }'
```

### Eliminar producto

```bash
curl -X DELETE "http://localhost:8000/api/v1/productos/1"
```

## Datos de Prueba

Ejemplos de productos para testing:

```json
[
  {
    "nombre": "Pan Francés",
    "sku": "PAN-0001",
    "categoria": "Pan",
    "precio_unitario": 1.25,
    "stock": 120
  },
  {
    "nombre": "Croissant",
    "sku": "PAS-0101",
    "categoria": "Pastelería",
    "precio_unitario": 2.75,
    "stock": 60
  },
  {
    "nombre": "Café Americano",
    "sku": "BEB-0001",
    "categoria": "Bebidas",
    "precio_unitario": 2.50,
    "stock": 200
  }
]
```

## Tests

Ejecutar tests:

```bash
# Con Docker
make test

# Local
pytest -v
```

Los tests incluyen:
- ✅ Creación de productos válidos
- ✅ Validación de SKU único
- ✅ Validación de categorías
- ✅ Validación de precios y stock
- ✅ Operaciones CRUD completas
- ✅ Manejo de errores 404/400

## Estructura del Proyecto

```
bakery_api/
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicación principal FastAPI
│   ├── database.py          # Configuración de base de datos
│   ├── models.py            # Modelos SQLAlchemy
│   ├── schemas.py           # Esquemas Pydantic
│   ├── crud.py              # Operaciones CRUD
│   └── routers/
│       └── productos.py     # Endpoints de productos
├── tests/
│   └── test_products.py     # Tests automatizados
├── alembic/                 # Migraciones de base de datos
├── docker-compose.yml       # Configuración Docker Compose
├── Dockerfile              # Imagen Docker
├── Makefile               # Comandos automatizados
├── requirements.txt       # Dependencias Python
└── README.md             # Este archivo
```

## Tecnologías Utilizadas

- **FastAPI**: Framework web moderno y rápido
- **PostgreSQL**: Base de datos relacional
- **SQLAlchemy**: ORM para Python
- **Alembic**: Herramienta de migraciones
- **Pydantic**: Validación de datos
- **Pytest**: Framework de testing
- **Docker**: Containerización
- **Uvicorn**: Servidor ASGI

## Contribución

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.
