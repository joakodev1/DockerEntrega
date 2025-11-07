# Entrega Backend + Frontend + Docker

Proyecto de ecommerce con:

- **Backend**: Django + Django REST Framework + JWT
- **Frontend**: React + Vite
- **DB**: PostgreSQL
- Orquestado con **Docker Compose**

## Estructura

```text
BackendPython/            # API Django (shopapi + catalog)
EntregaReact2/
  └─ backendReact/        # Frontend React
docker-compose.yml        # Orquesta frontend, backend y DB

## Requisitos

- Tener instalado **Docker Desktop**
- Tener activado **WSL 2** en Windows (ya lo hiciste)

---

##  Variables de entorno

Crear un archivo llamado `.env` en la raíz del proyecto (`ENTREGABACKENDREACT`) con este contenido de ejemplo:

SECRET_KEY=s!qz^4t4e+_@5(b6@4&1w#!v!eb%lwhqv*%3rfj8w$6m1l&2q
DEBUG=False
ALLOWED_HOSTS=127.0.0.1,localhost

POSTGRES_DB=appdb
POSTGRES_USER=appuser
POSTGRES_PASSWORD=apppass

DJANGO_SUPERUSER_USERNAME=admin
DJANGO_SUPERUSER_EMAIL=admin@example.com
DJANGO_SUPERUSER_PASSWORD=admin123

VITE_API_URL=http://localhost:8000

## Cómo probar el proyecto

### 🔹 Levantar el entorno
Desde la carpeta raíz (`ENTREGABACKENDREACT`):

```bash
docker compose up --build

Esto levantará automáticamente:

Backend (Django API)	8000	Servidor Django REST con endpoints de productos
Frontend (React + Vite + Nginx)	8080	Interfaz de la tienda
Base de datos (PostgreSQL)	interno	Gestiona la persistencia de datos

🔹 Endpoints principales
API raíz (Django REST Framework)	http://localhost:8000/api/

Lista de productos	http://localhost:8000/api/products/

Panel admin (requiere login)	http://localhost:8000/admin/

Frontend React	http://localhost:8080

🔹 Usuario administrador (autogenerado)
Usuario: admin
Contraseña: admin123
Email: admin@example.com

🔹 Para detener los contenedores
docker compose down

🧠 Tecnologías utilizadas

Backend: Django + Django REST Framework + JWT

Frontend: React + Vite + Nginx

Base de datos: PostgreSQL

Orquestación: Docker Compose