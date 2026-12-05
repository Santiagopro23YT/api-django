from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    AprendizViewSet,
    CursoViewSet,
    ProfesorViewSet,
    aprendices_por_curso,
    cursos_por_aprendiz,
    cursos_por_profesor,
    health_check,
)

router = DefaultRouter()
router.register(r"profesores", ProfesorViewSet, basename="profesor")
router.register(r"aprendices", AprendizViewSet, basename="aprendiz")
router.register(r"cursos", CursoViewSet, basename="curso")

urlpatterns = [
    path("health/", health_check, name="health-check"),
    path("profesores/<int:profesor_id>/cursos/", cursos_por_profesor, name="profesor-cursos"),
    path("aprendices/<int:aprendiz_id>/cursos/", cursos_por_aprendiz, name="aprendiz-cursos"),
    path("cursos/<int:curso_id>/aprendices/", aprendices_por_curso, name="curso-aprendices"),
    path("", include(router.urls)),
]
