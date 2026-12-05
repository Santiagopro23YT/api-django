# API de Gestión Académica

API REST construida con **Python**, **Django**, **Django REST Framework (DRF)** y **PostgreSQL** para administrar profesores, aprendices, cursos de formación, inscripciones y calificaciones con persistencia relacional.

Este proyecto adapta los requerimientos y reglas de negocio de [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) —originalmente una aplicación de consola con almacenamiento temporal en memoria— a una API web con base de datos persistente y documentación OpenAPI.

## Arquitectura

| Capa | Ubicación | Contenido |
|---|---|---|
| Configuración | `config/` | `settings.py` (variables de entorno, PostgreSQL, DRF, `drf-spectacular` y CORS), `urls.py`, `asgi.py` y `wsgi.py`. |
| Dominio y API REST | `api/` | `models.py`, `serializers.py`, `views.py`, `urls.py`, `admin.py` y `migrations/`. |
| Esquema relacional | `sql/schema.sql` | Definición SQL en PostgreSQL 16 de tablas, claves foráneas, restricciones `UNIQUE`, `CHECK` e índices. |
| Persistencia | `docker-compose.yml` · PostgreSQL 16 | Contenedor Docker con volumen persistente (`postgres_api_data`) o instancia local de PostgreSQL. |
| Documentación API | `/api/docs/` · `/api/redoc/` | Esquema OpenAPI (`/api/schema/`), Swagger UI y ReDoc con `drf-spectacular`. |

## Modelo de datos y reglas de negocio

![MER - Sistema de Gestión Académica](docs/evidencias/MER.png)

El modelo relacional conserva las entidades, validaciones y reglas de evaluación del sistema educativo original:

- **Persona** *(modelo abstracto)*: `nombre`, `documento` (único) y `edad` (entero mayor que `0`).
- **Profesor** *(hereda de `Persona`)*: `profesion`, `codigo` (único) y `especialidad`.
- **Aprendiz** *(hereda de `Persona`)*: `contacto`.
- **Curso**: `codigo` (único), `nombre`, `descripcion`, `duracion_horas` (entero mayor que `0`), `modalidad` (`Formación titulada` o `Formación complementaria`) y `profesor` responsable (`ForeignKey` a `Profesor`).
- **Inscripcion**: `aprendiz` (`ForeignKey`), `curso` (`ForeignKey`), `fecha` (fecha de inscripción) y `estado` (`Activa`, `Retirada` o `Finalizada`). No se permite duplicar la combinación `(aprendiz, curso)`.
- **Calificacion**: `inscripcion` (`ForeignKey`), número/orden de calificación y `valor` decimal entre `0.0` y `5.0`.

### Reglas de evaluación

- Una inscripción requiere un mínimo de **3 calificaciones** para calcular el promedio y emitir el resultado académico.
- Con menos de 3 calificaciones, el promedio es `null` y el resultado es **`Pendiente`**.
- Con 3 o más calificaciones, el resultado es **`Aprobado`** si el promedio es mayor o igual a **`3.0`**, o **`Reprobado`** si es inferior.
- Solo se permite gestionar calificaciones sobre inscripciones válidas de cursos asignados al profesor responsable.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/api/health/` | Verifica que la API y la conexión estén disponibles |
| `GET`, `POST` | `/api/profesores/` | Listar (con búsqueda por `documento`) y registrar profesores |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/profesores/{id}/` | Consultar, actualizar y eliminar un profesor |
| `GET` | `/api/profesores/{id}/cursos/` | Consultar los cursos asignados a un profesor |
| `GET`, `POST` | `/api/aprendices/` | Listar (con búsqueda por `documento`) y registrar aprendices |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/aprendices/{id}/` | Consultar, actualizar y eliminar un aprendiz |
| `GET` | `/api/aprendices/{id}/cursos/` | Consultar los cursos en los que está inscrito un aprendiz |
| `GET` | `/api/aprendices/{id}/rendimiento/` | Generar el informe de rendimiento académico de un aprendiz |
| `GET`, `POST` | `/api/cursos/` | Listar (con búsqueda por `codigo`) y registrar cursos con profesor responsable |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/cursos/{id}/` | Consultar, actualizar y eliminar un curso |
| `GET` | `/api/cursos/{id}/aprendices/` | Consultar los aprendices inscritos en un curso |
| `GET` | `/api/cursos/{id}/informe/` | Generar el informe académico consolidado del curso |
| `GET`, `POST` | `/api/inscripciones/` | Listar inscripciones e inscribir un aprendiz en un curso |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/inscripciones/{id}/` | Consultar, actualizar estado o eliminar una inscripción |
| `GET` | `/api/inscripciones/{id}/calificaciones/` | Consultar las calificaciones, promedio y resultado de una inscripción |
| `GET`, `POST` | `/api/calificaciones/` | Listar y registrar calificaciones (`0.0` a `5.0`) asociadas a una inscripción |
| `GET`, `PUT`, `PATCH`, `DELETE` | `/api/calificaciones/{id}/` | Consultar, modificar o eliminar una calificación existente |
| `GET` | `/api/schema/` · `/api/docs/` · `/api/redoc/` | Esquema OpenAPI, Swagger UI y ReDoc |

Los endpoints CRUD se implementan con `ModelViewSet` y `DefaultRouter`, y las consultas/informes académicos con vistas `@api_view` de Django REST Framework. Códigos de respuesta esperados: `200`, `201`, `204`, `400`, `404`, `409` y `500`, con respuestas JSON claras ante errores de validación o reglas de negocio.

## Requisitos previos

- **Python 3.10 o superior** (con soporte de `venv`; en Ubuntu instalar `python3-venv`).
- **Docker** (recomendado para PostgreSQL 16) o **PostgreSQL** instalado localmente.
- **Git**.

## Ejecución local

1. Crea y activa el entorno virtual en la raíz del repositorio:
   - **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
2. Instala las dependencias:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```
3. Copia `.env.example` a `.env` y completa las variables (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`):
   - **Windows (PowerShell):** `Copy-Item .env.example .env`
   - **Linux / macOS:** `cp .env.example .env`
4. Levanta PostgreSQL 16 con volumen persistente usando Docker Compose (o configura una base de datos local con las mismas credenciales):
   ```bash
   docker compose up -d
   ```
   *(También puedes levantarlo directamente con `docker run -d --name postgres_api_academica --env-file .env -p 5432:5432 -v postgres_api_data:/var/lib/postgresql/data postgres:16`. Si el puerto `5432` está ocupado por otro servicio de PostgreSQL, actualiza `DB_PORT=5433` en `.env`.)*
5. Aplica las migraciones y levanta el servidor de desarrollo:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver
   ```
   *(Opcional: ejecuta `python manage.py createsuperuser` para acceder al panel `/admin/`.)*
6. Comprueba la API y su documentación interactiva:
   - Health check: `http://127.0.0.1:8000/api/health/`
   - Swagger UI: `http://127.0.0.1:8000/api/docs/`
   - ReDoc: `http://127.0.0.1:8000/api/redoc/`

### Acceso desde clientes externos (red local / front-end)

Si se consume la API desde otro equipo o desde un cliente web en otro origen:

- Agrega la IP o dominio permitido a `ALLOWED_HOSTS` en `.env` y ejecuta `python manage.py runserver 0.0.0.0:8000`.
- Configura los orígenes autorizados con `django-cors-headers` (`CORS_ALLOWED_ORIGINS`) cuando un navegador consuma la API desde otro dominio o puerto.

## Evidencias

| Evidencia | Captura |
|---|---|
| Modelo Entidad-Relación (MER) | [MER.png](docs/evidencias/MER.png) |
| Tablas relacionales y migraciones en PostgreSQL | [01-postgresql-tablas.png](docs/evidencias/01-postgresql-tablas.png) |
| Panel de administración Django (`/admin/`) con los 5 modelos | [02-admin-modelos.png](docs/evidencias/02-admin-modelos.png) |
| Respuesta de `GET /api/health/` en ejecución | [03-api-health.png](docs/evidencias/03-api-health.png) |
| Consulta `GET /api/profesores/1/cursos/` en ejecución | [04-api-profesores-cursos.png](docs/evidencias/04-api-profesores-cursos.png) |
| Listado y formulario `GET/POST /api/aprendices/` en ejecución | [05-api-aprendices.png](docs/evidencias/05-api-aprendices.png) |
| Evaluación `GET /api/inscripciones/1/calificaciones/` (promedio y resultado) | [06-api-inscripcion-calificaciones.png](docs/evidencias/06-api-inscripcion-calificaciones.png) |
| Informe consolidado `GET /api/cursos/1/informe/` en ejecución | [07-api-curso-informe.png](docs/evidencias/07-api-curso-informe.png) |
| Documentación interactiva Swagger UI (`/api/docs/`) | [08-swagger-docs.png](docs/evidencias/08-swagger-docs.png) |
| Contenedor PostgreSQL, volumen persistente y registros en BD | [09-docker-volumen-persistencia.png](docs/evidencias/09-docker-volumen-persistencia.png) |
| Ejecución y logs de PostgreSQL con `docker-compose.yml` | [10-docker-compose-ejecucion.png](docs/evidencias/10-docker-compose-ejecucion.png) |

## Documentación

[Guía de colaboración](CONTRIBUTING.md) · [Convenciones de commits](docs/COMMITS.md) · [Historial de cambios](CHANGELOG.md)
