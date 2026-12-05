# Historial de cambios

Registro de los commits del repositorio, agrupados por la integración (Pull Requests) que los llevó de `dev` a `main`. Cada commit enlaza a su detalle en GitHub e indica el requerimiento funcional (RF) o no funcional (RNF) del proyecto que atiende.

## Cobertura de requerimientos del proyecto

| Requerimiento | Descripción | Commits |
|---|---|---|
| **RF1** | Health check `GET /api/health/` y base del proyecto Django + DRF | Pendiente |
| **RF2** | Gestión de profesores (`/api/profesores/` y cursos asignados por profesor) | Pendiente |
| **RF3** | Gestión de aprendices (`/api/aprendices/` y cursos por aprendiz) | Pendiente |
| **RF4** | Gestión de cursos (`/api/cursos/`, modalidades y asignación de profesor responsable) | Pendiente |
| **RF5** | Gestión de inscripciones (`/api/inscripciones/`, estados y unicidad por aprendiz y curso) | Pendiente |
| **RF6** | Registro, modificación y consulta de calificaciones (`0.0` a `5.0`) con cálculo de promedio y estado (`Pendiente`, `Aprobado`, `Reprobado`) | Pendiente |
| **RF7** | Informes académicos por curso y de rendimiento por aprendiz | Pendiente |
| **RNF1** | Persistencia en PostgreSQL (Docker con volumen persistente o instancia local), esquema `sql/schema.sql` y migraciones de Django | Pendiente |
| **RNF2** | Configuración por variables de entorno en `.env` y plantilla `.env.example` | Pendiente |
| **RNF3** | `.gitignore` para `.env`, `venv/`, `__pycache__/`, `db.sqlite3` e IDE | Pendiente |
| **RNF4** | Validaciones de dominio, códigos HTTP estándar y respuestas JSON claras | Pendiente |
| **RNF5** | Documentación interactiva OpenAPI / Swagger (`drf-spectacular`) y panel `/admin/` | Pendiente |
| **RNF6** | Documentación del repositorio (`README.md`, `CONTRIBUTING.md`, `docs/COMMITS.md`, `CHANGELOG.md`) y evidencias de ejecución en `docs/evidencias/` | Pendiente |

## [En preparación] — API de Gestión Académica (Django + DRF + PostgreSQL)

Adaptación del proyecto de consola [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) —originalmente con datos en memoria— hacia una API REST con **Python**, **Django**, **Django REST Framework** y persistencia relacional en **PostgreSQL**.

### Base del repositorio

- [`af7fdbc`](https://github.com/Santiagopro23YT/prueba/commit/af7fdbc) Initial commit — **—**
