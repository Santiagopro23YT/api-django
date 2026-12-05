# Guía de colaboración

Para consultar la arquitectura, el modelo de datos, las reglas de negocio y los pasos de preparación del entorno, revisa el [README](README.md).

## Ramas

| Rama | Propósito |
|---|---|
| `dev` | Integración del trabajo de desarrollo. |
| `qa` | Verificación de los cambios integrados antes de promoverlos a la rama estable. |
| `main` | Estado estable aprobado de la API. |

1. Crea la rama de trabajo a partir de `dev` y abre un Pull Request hacia `dev`.
2. Promueve los cambios de `dev` a `qa` mediante un Pull Request. Comprueba en `qa` el levantamiento de PostgreSQL, la ejecución de migraciones, `/api/health/`, los flujos CRUD y reglas de negocio (`profesores`, `aprendices`, `cursos`, `inscripciones`, `calificaciones`), los informes académicos y la documentación en `/api/docs/`.
3. Promueve de `qa` a `main` mediante un Pull Request una vez aprobada la verificación. Si encuentras un problema, corrígelo en `dev` y repite la promoción.

El propietario puede autorizar publicaciones directas en `dev`. Consulta las [reglas de autoría y publicación](docs/COMMITS.md).

## Trabajo en copias aisladas

Trabaja siempre en copias aisladas para no alterar la copia principal ni los datos de desarrollo:

1. **Código:** crea cada rama de trabajo desde `dev` en una copia aislada con `git worktree`, y elimínala al integrar el cambio:

   ```bash
   git worktree add ../prueba-<rama> -b <rama> origin/dev
   git worktree remove ../prueba-<rama>
   ```

2. **Pruebas:** `python manage.py test` crea y destruye automáticamente una base de datos temporal de pruebas en PostgreSQL, sin tocar los datos de desarrollo.
3. **Datos:** usa solo datos ficticios en pruebas, ejemplos y capturas.

## Issues

- Usa un título específico e indica el módulo o capa afectada (`profesores`, `aprendices`, `cursos`, `inscripciones`, `calificaciones`, `informes`, `health`, `models`, `serializers`, `views`, `config`, `docker` o `docs`).
- Para un error, describe los pasos para reproducirlo, el código HTTP (`200`, `201`, `400`, `404`, `409`, `500`) o mensaje mostrado y el resultado esperado.
- Para una mejora, explica la necesidad, el alcance y el resultado esperado.
- Usa datos ficticios en ejemplos, variables de plantilla y capturas; nunca expongas credenciales reales ni archivos `.env`.

## Pruebas locales en entorno controlado

Antes de abrir un Pull Request o promover cambios a `qa`:

1. Verifica que el entorno virtual (`venv`) esté activado y que estés usando un archivo `.env` local derivado de `.env.example` (nunca confirmes `.env` en Git).
2. Comprueba que PostgreSQL esté activo (por ejemplo con `docker ps`) y que el volumen mantenga la persistencia de los datos.
3. Verifica que las migraciones estén al día y aplicadas (`python manage.py makemigrations` y `python manage.py migrate`).
4. Ejecuta las pruebas automatizadas con `python manage.py test` en tu copia aislada.
5. Verifica que la API responda en `GET /api/health/`, prueba los endpoints de `profesores`, `aprendices`, `cursos`, `inscripciones`, `calificaciones` e informes, y confirma que la documentación interactiva cargue en `/api/docs/`.
6. Confirma que `git status` no incluya `.env`, `venv/`, `__pycache__/`, `*.pyc`, `db.sqlite3` ni temporales del IDE.

## Pull Requests

- Usa en la descripción dos secciones: **Objetivo**, con una frase sobre qué se integra y en qué rama, y **Cambios incorporados**, con un punto breve por cambio. No incluyas verificaciones ni pendientes. Referencia el Issue si existe.
- Comprueba que los archivos incluidos correspondan al alcance y que la rama de destino sea la correcta.
- Atiende las observaciones de revisión antes de integrar el cambio.
