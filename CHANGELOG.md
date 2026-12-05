# Historial de cambios

Registro de los commits del repositorio, agrupados por la integración (Pull Requests) que los llevó de `dev` a `main`. Cada commit enlaza a su detalle en GitHub e indica el requerimiento funcional (RF) o no funcional (RNF) del proyecto que atiende.

## Cobertura de requerimientos del proyecto

| Requerimiento | Descripción | Commits |
|---|---|---|
| **RF1** | Health check `GET /api/health/` y base del proyecto Django + DRF | [`8fd85a4`](https://github.com/Santiagopro23YT/api-django/commit/8fd85a4) |
| **RF2** | Gestión de profesores (`/api/profesores/` y cursos asignados por profesor) | [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931), [`e5e2625`](https://github.com/Santiagopro23YT/api-django/commit/e5e2625), [`4ebecc5`](https://github.com/Santiagopro23YT/api-django/commit/4ebecc5), [`4d42cd4`](https://github.com/Santiagopro23YT/api-django/commit/4d42cd4) |
| **RF3** | Gestión de aprendices (`/api/aprendices/` y cursos por aprendiz) | [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931), [`e5e2625`](https://github.com/Santiagopro23YT/api-django/commit/e5e2625), [`4ebecc5`](https://github.com/Santiagopro23YT/api-django/commit/4ebecc5), [`4d42cd4`](https://github.com/Santiagopro23YT/api-django/commit/4d42cd4) |
| **RF4** | Gestión de cursos (`/api/cursos/`, modalidades y asignación de profesor responsable) | [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931), [`e5e2625`](https://github.com/Santiagopro23YT/api-django/commit/e5e2625), [`4ebecc5`](https://github.com/Santiagopro23YT/api-django/commit/4ebecc5), [`4d42cd4`](https://github.com/Santiagopro23YT/api-django/commit/4d42cd4) |
| **RF5** | Gestión de inscripciones (`/api/inscripciones/`, estados y unicidad por aprendiz y curso) | [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931), [`e5e2625`](https://github.com/Santiagopro23YT/api-django/commit/e5e2625), [`4c049bc`](https://github.com/Santiagopro23YT/api-django/commit/4c049bc), [`057a7bf`](https://github.com/Santiagopro23YT/api-django/commit/057a7bf) |
| **RF6** | Registro, modificación y consulta de calificaciones (`0.0` a `5.0`) con cálculo de promedio y estado (`Pendiente`, `Aprobado`, `Reprobado`) | [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931), [`e5e2625`](https://github.com/Santiagopro23YT/api-django/commit/e5e2625), [`4c049bc`](https://github.com/Santiagopro23YT/api-django/commit/4c049bc), [`057a7bf`](https://github.com/Santiagopro23YT/api-django/commit/057a7bf) |
| **RF7** | Informes académicos por curso y de rendimiento por aprendiz | [`057a7bf`](https://github.com/Santiagopro23YT/api-django/commit/057a7bf) |
| **RNF1** | Persistencia en PostgreSQL (Docker con volumen persistente o instancia local), esquema `sql/schema.sql` y migraciones de Django | [`caef462`](https://github.com/Santiagopro23YT/api-django/commit/caef462), [`218ce16`](https://github.com/Santiagopro23YT/api-django/commit/218ce16), [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931), [`dbcfb5e`](https://github.com/Santiagopro23YT/api-django/commit/dbcfb5e), [`e5e2625`](https://github.com/Santiagopro23YT/api-django/commit/e5e2625), [`9e4014c`](https://github.com/Santiagopro23YT/api-django/commit/9e4014c) |
| **RNF2** | Configuración por variables de entorno en `.env` y plantilla `.env.example` | [`caef462`](https://github.com/Santiagopro23YT/api-django/commit/caef462) |
| **RNF3** | `.gitignore` para `.env`, `venv/`, `__pycache__/`, `db.sqlite3` e IDE | [`caef462`](https://github.com/Santiagopro23YT/api-django/commit/caef462) |
| **RNF4** | Validaciones de dominio, códigos HTTP estándar y respuestas JSON claras | [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931), [`4ebecc5`](https://github.com/Santiagopro23YT/api-django/commit/4ebecc5), [`4d42cd4`](https://github.com/Santiagopro23YT/api-django/commit/4d42cd4), [`4c049bc`](https://github.com/Santiagopro23YT/api-django/commit/4c049bc), [`057a7bf`](https://github.com/Santiagopro23YT/api-django/commit/057a7bf) |
| **RNF5** | Documentación interactiva OpenAPI / Swagger (`drf-spectacular`) y panel `/admin/` | [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931), [`e5e2625`](https://github.com/Santiagopro23YT/api-django/commit/e5e2625), [`c3095b6`](https://github.com/Santiagopro23YT/api-django/commit/c3095b6) |
| **RNF6** | Documentación del repositorio (`README.md`, `CONTRIBUTING.md`, `docs/COMMITS.md`, `CHANGELOG.md`) y evidencias de ejecución en `docs/evidencias/` | [`315ea52`](https://github.com/Santiagopro23YT/api-django/commit/315ea52), [`8b13fd2`](https://github.com/Santiagopro23YT/api-django/commit/8b13fd2), [`ce7320d`](https://github.com/Santiagopro23YT/api-django/commit/ce7320d), [`59c8262`](https://github.com/Santiagopro23YT/api-django/commit/59c8262), [`2f9c3a2`](https://github.com/Santiagopro23YT/api-django/commit/2f9c3a2), [`f15c846`](https://github.com/Santiagopro23YT/api-django/commit/f15c846), [`63841f7`](https://github.com/Santiagopro23YT/api-django/commit/63841f7), [`3035e95`](https://github.com/Santiagopro23YT/api-django/commit/3035e95), [`8058455`](https://github.com/Santiagopro23YT/api-django/commit/8058455), [`88ddad8`](https://github.com/Santiagopro23YT/api-django/commit/88ddad8), [`9c42834`](https://github.com/Santiagopro23YT/api-django/commit/9c42834), [`77d9837`](https://github.com/Santiagopro23YT/api-django/commit/77d9837), [`8b8f2a4`](https://github.com/Santiagopro23YT/api-django/commit/8b8f2a4) |

## [1.0.0] — API de Gestión Académica (Django + DRF + PostgreSQL)

Adaptación del proyecto de consola [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) —originalmente con datos en memoria— hacia una API REST con **Python**, **Django**, **Django REST Framework** y persistencia relacional en **PostgreSQL**.

### Base del repositorio y documentación inicial ([#1](https://github.com/Santiagopro23YT/api-django/pull/1), [#2](https://github.com/Santiagopro23YT/api-django/pull/2), [#3](https://github.com/Santiagopro23YT/api-django/pull/3))

- [`af7fdbc`](https://github.com/Santiagopro23YT/api-django/commit/af7fdbc) Initial commit — **—**
- [`315ea52`](https://github.com/Santiagopro23YT/api-django/commit/315ea52) docs: definir arquitectura, modelo y ejecución de la api en django — **RNF6**
- [`8b13fd2`](https://github.com/Santiagopro23YT/api-django/commit/8b13fd2) docs: adaptar guías de colaboración y convenciones de commits — **RNF6**
- [`ce7320d`](https://github.com/Santiagopro23YT/api-django/commit/ce7320d) docs: adaptar historial de cambios y cobertura de requerimientos — **RNF6**

### Entregable 1 — Base Django, PostgreSQL y `/api/health/` ([#4](https://github.com/Santiagopro23YT/api-django/pull/4), [#5](https://github.com/Santiagopro23YT/api-django/pull/5), [#6](https://github.com/Santiagopro23YT/api-django/pull/6))

- [`caef462`](https://github.com/Santiagopro23YT/api-django/commit/caef462) build(config): configurar entorno, dependencias y gitignore de django — **RNF1, RNF2, RNF3**
- [`8fd85a4`](https://github.com/Santiagopro23YT/api-django/commit/8fd85a4) feat(api): inicializar proyecto django con postgresql y endpoint health — **RF1**

### Entregable 2 — Esquema SQL, modelos relacionales, `/admin/` y evidencias ([#7](https://github.com/Santiagopro23YT/api-django/pull/7), [#8](https://github.com/Santiagopro23YT/api-django/pull/8), [#9](https://github.com/Santiagopro23YT/api-django/pull/9))

- [`218ce16`](https://github.com/Santiagopro23YT/api-django/commit/218ce16) feat(sql): definir esquema relacional en postgresql — **RNF1**
- [`2a88931`](https://github.com/Santiagopro23YT/api-django/commit/2a88931) feat(models): implementar modelos relacionales, migracion y admin — **RF2, RF3, RF4, RF5, RF6, RNF1, RNF4, RNF5**
- [`59c8262`](https://github.com/Santiagopro23YT/api-django/commit/59c8262) docs: reemplazar apartado de tests por evidencias de ejecucion — **RNF6**

### Claves explícitas en el esquema SQL y diagrama MER ([#10](https://github.com/Santiagopro23YT/api-django/pull/10), [#11](https://github.com/Santiagopro23YT/api-django/pull/11), [#12](https://github.com/Santiagopro23YT/api-django/pull/12), [#13](https://github.com/Santiagopro23YT/api-django/pull/13), [#14](https://github.com/Santiagopro23YT/api-django/pull/14), [#15](https://github.com/Santiagopro23YT/api-django/pull/15))

- [`dbcfb5e`](https://github.com/Santiagopro23YT/api-django/commit/dbcfb5e) refactor(sql): usar nombres explicitos de claves en schema.sql — **RNF1**
- [`e5e2625`](https://github.com/Santiagopro23YT/api-django/commit/e5e2625) refactor(models): alinear claves de modelos y admin con schema.sql — **RF2, RF3, RF4, RF5, RF6, RNF1, RNF5**
- [`2f9c3a2`](https://github.com/Santiagopro23YT/api-django/commit/2f9c3a2) docs: agregar diagrama mer a evidencias y enlazarlo en readme — **RNF6**

### Cierre del entregable 2 ([#16](https://github.com/Santiagopro23YT/api-django/pull/16), [#17](https://github.com/Santiagopro23YT/api-django/pull/17), [#18](https://github.com/Santiagopro23YT/api-django/pull/18))

- [`f15c846`](https://github.com/Santiagopro23YT/api-django/commit/f15c846) docs: actualizar evidencia de tablas y migraciones en postgresql — **RNF6**
- [`63841f7`](https://github.com/Santiagopro23YT/api-django/commit/63841f7) docs: registrar commits y prs de entregables 1 y 2 en changelog — **RNF6**

### Entregable 3 — CRUD de profesores, aprendices y cursos ([#19](https://github.com/Santiagopro23YT/api-django/pull/19), [#20](https://github.com/Santiagopro23YT/api-django/pull/20), [#21](https://github.com/Santiagopro23YT/api-django/pull/21))

- [`4ebecc5`](https://github.com/Santiagopro23YT/api-django/commit/4ebecc5) feat(serializers): crear serializers de profesores, aprendices y cursos — **RF2, RF3, RF4, RNF4**
- [`4d42cd4`](https://github.com/Santiagopro23YT/api-django/commit/4d42cd4) feat(views): exponer crud y consultas de profesores, aprendices y cursos — **RF2, RF3, RF4, RNF4**
- [`3035e95`](https://github.com/Santiagopro23YT/api-django/commit/3035e95) docs: agregar evidencias y changelog del entregable 3 — **RNF6**

### Entregable 4 — Inscripciones, calificaciones e informes académicos ([#22](https://github.com/Santiagopro23YT/api-django/pull/22), [#23](https://github.com/Santiagopro23YT/api-django/pull/23), [#24](https://github.com/Santiagopro23YT/api-django/pull/24))

- [`4c049bc`](https://github.com/Santiagopro23YT/api-django/commit/4c049bc) feat(serializers): crear serializers de inscripciones y calificaciones — **RF5, RF6, RNF4**
- [`057a7bf`](https://github.com/Santiagopro23YT/api-django/commit/057a7bf) feat(views): exponer inscripciones, calificaciones e informes academicos — **RF5, RF6, RF7, RNF4**
- [`8058455`](https://github.com/Santiagopro23YT/api-django/commit/8058455) docs: agregar evidencias y changelog del entregable 4 — **RNF6**

### Entregable 5 — Documentación Swagger (`drf-spectacular`) y cierre final ([#25](https://github.com/Santiagopro23YT/api-django/pull/25), [#26](https://github.com/Santiagopro23YT/api-django/pull/26), [#27](https://github.com/Santiagopro23YT/api-django/pull/27))

- [`c3095b6`](https://github.com/Santiagopro23YT/api-django/commit/c3095b6) feat(config): configurar swagger y redoc con drf-spectacular — **RNF5**
- [`88ddad8`](https://github.com/Santiagopro23YT/api-django/commit/88ddad8) docs: agregar evidencia de swagger y cerrar changelog del proyecto — **RNF6**

### Evidencia de persistencia Docker y soporte `docker-compose.yml` ([#28](https://github.com/Santiagopro23YT/api-django/pull/28), [#29](https://github.com/Santiagopro23YT/api-django/pull/29), [#30](https://github.com/Santiagopro23YT/api-django/pull/30), [#31](https://github.com/Santiagopro23YT/api-django/pull/31), [#32](https://github.com/Santiagopro23YT/api-django/pull/32), [#33](https://github.com/Santiagopro23YT/api-django/pull/33), [#34](https://github.com/Santiagopro23YT/api-django/pull/34), [#35](https://github.com/Santiagopro23YT/api-django/pull/35), [#36](https://github.com/Santiagopro23YT/api-django/pull/36))

- [`9c42834`](https://github.com/Santiagopro23YT/api-django/commit/9c42834) docs: agregar evidencia de docker, volumen persistente y datos en bd — **RNF6**
- [`9e4014c`](https://github.com/Santiagopro23YT/api-django/commit/9e4014c) build(docker): agregar docker-compose.yml para postgresql con volumen — **RNF1**
- [`77d9837`](https://github.com/Santiagopro23YT/api-django/commit/77d9837) docs: documentar ejecucion de postgresql con docker compose — **RNF6**
- [`8b8f2a4`](https://github.com/Santiagopro23YT/api-django/commit/8b8f2a4) docs: agregar evidencia de ejecucion con docker compose — **RNF6**
