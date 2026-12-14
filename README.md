# Run Event Payment Automation

English | [Español](#español)

## Overview

Run Event Payment Automation is a full-stack race registration application for 5K and 10K events. It collects runner and emergency-contact information, creates registrations, calculates the category price, and optionally sends registration data to n8n for additional automation.

The project includes:

- A React 19 registration form
- A FastAPI registration API
- SQLite support for local development
- PostgreSQL support for Docker or production deployments
- SQLAlchemy models for runners, registrations, emergency information, and payment events
- Optional n8n webhook integration
- Docker Compose support for n8n

## Technology

### Frontend

- React 19
- TypeScript
- Vite
- TanStack Router
- React Hook Form
- Tailwind CSS
- Oxlint

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- HTTPX
- SQLite or PostgreSQL

### Automation

- n8n

## Project Structure

```text
run_eventpayment-automation/
├── backend/
│   ├── app/
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── database.py
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   ├── repositories/
│   │   ├── routers/
│   │   └── services/
│   ├── main.py
│   ├── requirements.txt
│   └── run_eventpayment.db
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   └── routes/
│   ├── package.json
│   └── vite.config.ts
├── workflows/
├── docker-compose.yml
└── README.md
```

## Prerequisites

- Python 3.10 or newer
- Node.js 20 or newer
- npm
- Docker and Docker Compose
- PostgreSQL, if PostgreSQL is preferred over SQLite

## Backend Setup

From the project root:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create `backend/.env`:

```env
DATABASE_URL=sqlite:///./run_eventpayment.db

PRICE_5K_COP=30000
PRICE_10K_COP=45000

APP_ENV=development
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173

N8N_REGISTRATION_WEBHOOK_URL=http://localhost:5678/webhook-test/race-registration
N8N_WEBHOOK_SECRET=replace-with-a-secret
```

The prices are stored as whole Colombian pesos (COP).

Start the API:

```powershell
cd backend
.venv\Scripts\Activate.ps1
uvicorn main:app --reload --port 8000
```

API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

## Frontend Setup

From the project root:

```powershell
cd frontend
npm install
npm run dev
```

By default, Vite serves the frontend at http://localhost:5173.

The registration form sends requests to:

```text
POST http://127.0.0.1:8000/registrations
```

The API URL is currently hardcoded in `frontend/src/components/RegisterForm.tsx`. Update it if the backend runs on a different host or port.

## PostgreSQL Setup

SQLite is used by default. To use PostgreSQL, set `DATABASE_URL` in `backend/.env`:

```env
DATABASE_URL=postgresql+psycopg://runflow:runflow_secret@localhost:5432/runflow_db
```

The Docker Compose file currently starts n8n only. The PostgreSQL variables in `backend/.env.example` are reserved for an extended PostgreSQL deployment.

## n8n Setup

Start n8n:

```powershell
docker compose up -d
```

Open n8n at http://localhost:5678.

Create a webhook workflow and set its test or production URL in `N8N_REGISTRATION_WEBHOOK_URL`. The backend does not require n8n; if the webhook URL is empty, registration data is stored locally without a webhook request.

For each successful registration, the API sends a payload similar to:

```json
{
  "registration_id": 1,
  "runner_id": 1,
  "firstname": "Jane",
  "lastname": "Doe",
  "document_id": "12345678",
  "phone_number": "3001234567",
  "email": "jane@example.com",
  "category": "FIVE_K",
  "amount_in_cop": 30000,
  "tshirt_size": "m",
  "status": "pending"
}
```

When `N8N_WEBHOOK_SECRET` is configured, the webhook request includes:

```text
X-Webhook-Secret: replace-with-a-secret
```

Place reusable n8n workflow JSON files in `workflows/` when needed.

## API

### Create a registration

```http
POST /registrations
Content-Type: application/json
```

Example request:

```json
{
  "firstname": "Jane",
  "lastname": "Doe",
  "document_id": "12345678",
  "birthday": "1995-06-15",
  "phone_number": "3001234567",
  "email": "jane@example.com",
  "blood_type": "O+",
  "eps": "Example EPS",
  "emergency_contact_name": "John Doe",
  "emergency_contact_phone": "3007654321",
  "tshirt_size": "m",
  "category": "FIVE_K"
}
```

Supported race categories:

- `FIVE_K` — 30,000 COP by default
- `TEN_K` — 45,000 COP by default

Supported T-shirt size values:

- `xs`
- `s`
- `m`
- `l`
- `xl`

Response behavior:

- `201 Created`: The runner and registration were saved successfully
- `400 Bad Request`: The race category is not supported
- `409 Conflict`: A runner with the document ID already exists
- `422 Unprocessable Entity`: Request validation failed

## Frontend Commands

```powershell
npm run dev      # Start the development server
npm run build    # Check TypeScript and create a production build
npm run lint     # Run Oxlint
npm run preview  # Preview the production build
```

## Docker Commands

```powershell
docker compose up -d      # Start n8n
docker compose down       # Stop n8n
docker compose logs -f    # Follow n8n logs
```

## Production Considerations

- Replace default secrets and webhook values
- Use PostgreSQL instead of SQLite
- Configure CORS for the production frontend domain
- Run the API behind HTTPS
- Add authentication and authorization
- Integrate a real payment provider
- Use the API URL from an environment variable
- Store n8n workflows in version control
- Add backend and frontend automated tests

---

# Español

## Descripción

Run Event Payment Automation es una aplicación full-stack para gestionar inscripciones a carreras de 5K y 10K. Permite recopilar datos del corredor y contactos de emergencia, crear registros, calcular el precio según la categoría y enviar opcionalmente los datos a n8n para continuar el proceso automatizado.

El proyecto incluye:

- Formulario de inscripción en React 19
- API de inscripciones con FastAPI
- SQLite para desarrollo local
- PostgreSQL para Docker o producción
- Modelos SQLAlchemy para corredores, inscripciones, información de emergencia y eventos de pago
- Integración opcional con n8n mediante webhooks
- Docker Compose para ejecutar n8n

## Tecnologías

### Frontend

- React 19
- TypeScript
- Vite
- TanStack Router
- React Hook Form
- Tailwind CSS
- Oxlint

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- HTTPX
- SQLite o PostgreSQL

### Automatización

- n8n

## Estructura del proyecto

```text
run_eventpayment-automation/
├── backend/
│   ├── app/
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── database.py
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   ├── repositories/
│   │   ├── routers/
│   │   └── services/
│   ├── main.py
│   ├── requirements.txt
│   └── run_eventpayment.db
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   └── routes/
│   ├── package.json
│   └── vite.config.ts
├── workflows/
├── docker-compose.yml
└── README.md
```

## Requisitos

- Python 3.10 o superior
- Node.js 20 o superior
- npm
- Docker y Docker Compose
- PostgreSQL, si se desea utilizar este motor en lugar de SQLite

## Configuración del backend

Desde la raíz del proyecto:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Crear `backend/.env`:

```env
DATABASE_URL=sqlite:///./run_eventpayment.db

PRICE_5K_COP=30000
PRICE_10K_COP=45000

APP_ENV=development
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173

N8N_REGISTRATION_WEBHOOK_URL=http://localhost:5678/webhook-test/race-registration
N8N_WEBHOOK_SECRET=reemplaza-esta-clave
```

Los precios se almacenan como pesos colombianos enteros (COP).

Iniciar la API:

```powershell
cd backend
.venv\Scripts\Activate.ps1
uvicorn main:app --reload --port 8000
```

Documentación disponible:

- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI JSON: http://127.0.0.1:8000/openapi.json

## Configuración del frontend

Desde la raíz del proyecto:

```powershell
cd frontend
npm install
npm run dev
```

Por defecto, Vite sirve el frontend en http://localhost:5173.

El formulario envía solicitudes a:

```text
POST http://127.0.0.1:8000/registrations
```

La URL está escrita directamente en `frontend/src/components/RegisterForm.tsx`. Debe cambiarse si el backend utiliza otro host o puerto.

## Configuración con PostgreSQL

Por defecto se utiliza SQLite. Para usar PostgreSQL, configurar `DATABASE_URL` en `backend/.env`:

```env
DATABASE_URL=postgresql+psycopg://runflow:runflow_secret@localhost:5432/runflow_db
```

Docker Compose actualmente inicia solamente n8n. Las variables de PostgreSQL de `backend/.env.example` corresponden a una extensión futura o a un despliegue que incluya ese servicio.

## Configuración de n8n

Iniciar n8n:

```powershell
docker compose up -d
```

Abrir n8n en http://localhost:5678.

Crear un flujo de webhook y configurar su URL de prueba o producción en `N8N_REGISTRATION_WEBHOOK_URL`. n8n no es obligatorio: si la URL está vacía, las inscripciones se guardarán localmente sin realizar una petición de webhook.

Por cada inscripción creada, la API envía un contenido similar a:

```json
{
  "registration_id": 1,
  "runner_id": 1,
  "firstname": "Jane",
  "lastname": "Doe",
  "document_id": "12345678",
  "phone_number": "3001234567",
  "email": "jane@example.com",
  "category": "FIVE_K",
  "amount_in_cop": 30000,
  "tshirt_size": "m",
  "status": "pending"
}
```

Si se configura `N8N_WEBHOOK_SECRET`, la petición incluye:

```text
X-Webhook-Secret: reemplaza-esta-clave
```

Los archivos de flujos reutilizables de n8n pueden almacenarse en `workflows/`.

## API

### Crear una inscripción

```http
POST /registrations
Content-Type: application/json
```

Ejemplo de solicitud:

```json
{
  "firstname": "Jane",
  "lastname": "Doe",
  "document_id": "12345678",
  "birthday": "1995-06-15",
  "phone_number": "3001234567",
  "email": "jane@example.com",
  "blood_type": "O+",
  "eps": "EPS de ejemplo",
  "emergency_contact_name": "John Doe",
  "emergency_contact_phone": "3007654321",
  "tshirt_size": "m",
  "category": "FIVE_K"
}
```

Categorías admitidas:

- `FIVE_K` — 30.000 COP por defecto
- `TEN_K` — 45.000 COP por defecto

Tallas admitidas:

- `xs`
- `s`
- `m`
- `l`
- `xl`

Respuestas de la API:

- `201 Created`: El corredor y la inscripción fueron guardados
- `400 Bad Request`: La categoría no es admitida
- `409 Conflict`: Ya existe un corredor con el documento indicado
- `422 Unprocessable Entity`: La solicitud no pasó las validaciones

## Comandos del frontend

```powershell
npm run dev      # Iniciar el servidor de desarrollo
npm run build    # Validar TypeScript y crear el despliegue
npm run lint     # Ejecutar Oxlint
npm run preview  # Previsualizar el despliegue
```

## Comandos de Docker

```powershell
docker compose up -d      # Iniciar n8n
docker compose down       # Detener n8n
docker compose logs -f    # Ver los registros de n8n
```

## Consideraciones para producción

- Cambiar secretos y valores de webhook predeterminados
- Utilizar PostgreSQL en lugar de SQLite
- Configurar CORS con el dominio del frontend
- Ejecutar la API mediante HTTPS
- Añadir autenticación y autorización
- Integrar un proveedor de pagos real
- Leer la URL de la API desde una variable de entorno
- Guardar los flujos de n8n en el repositorio
- Añadir pruebas automatizadas al backend y frontend