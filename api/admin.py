from django.contrib import admin

from .models import Aprendiz, Calificacion, Curso, Inscripcion, Profesor


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = (
        "id_profesores",
        "codigo",
        "nombre",
        "documento",
        "profesion",
        "especialidad",
    )
    search_fields = ("codigo", "nombre", "documento", "especialidad")


@admin.register(Aprendiz)
class AprendizAdmin(admin.ModelAdmin):
    list_display = ("id_aprendices", "nombre", "documento", "edad", "contacto")
    search_fields = ("nombre", "documento", "contacto")


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("id_cursos", "codigo", "nombre", "modalidad", "duracion_horas", "profesor")
    list_filter = ("modalidad",)
    search_fields = ("codigo", "nombre", "profesor__nombre")


@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ("id_inscripciones", "aprendiz", "curso", "fecha", "estado")
    list_filter = ("estado", "fecha")
    search_fields = ("aprendiz__nombre", "aprendiz__documento", "curso__codigo", "curso__nombre")


@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ("id_calificaciones", "inscripcion", "valor", "creado_en")
    list_filter = ("inscripcion__curso",)
    search_fields = ("inscripcion__aprendiz__nombre", "inscripcion__curso__codigo")
