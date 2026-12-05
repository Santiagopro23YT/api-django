from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    AprendizViewSet,
    CalificacionViewSet,
    CursoViewSet,
    InscripcionViewSet,
    ProfesorViewSet,
    aprendices_por_curso,
    calificaciones_por_inscripcion,
    cursos_por_aprendiz,
    cursos_por_profesor,
    health_check,
    informe_por_curso,
    rendimiento_por_aprendiz,
)

router = DefaultRouter()
router.register(r"profesores", ProfesorViewSet, basename="profesor")
router.register(r"aprendices", AprendizViewSet, basename="aprendiz")
router.register(r"cursos", CursoViewSet, basename="curso")
router.register(r"inscripciones", InscripcionViewSet, basename="inscripcion")
router.register(r"calificaciones", CalificacionViewSet, basename="calificacion")

urlpatterns = [
    path("health/", health_check, name="health-check"),
    path("profesores/<int:profesor_id>/cursos/", cursos_por_profesor, name="profesor-cursos"),
    path("aprendices/<int:aprendiz_id>/cursos/", cursos_por_aprendiz, name="aprendiz-cursos"),
    path(
        "aprendices/<int:aprendiz_id>/rendimiento/",
        rendimiento_por_aprendiz,
        name="aprendiz-rendimiento",
    ),
    path("cursos/<int:curso_id>/aprendices/", aprendices_por_curso, name="curso-aprendices"),
    path("cursos/<int:curso_id>/informe/", informe_por_curso, name="curso-informe"),
    path(
        "inscripciones/<int:inscripcion_id>/calificaciones/",
        calificaciones_por_inscripcion,
        name="inscripcion-calificaciones",
    ),
    path("", include(router.urls)),
]
