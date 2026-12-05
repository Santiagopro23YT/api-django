from django.db.models.deletion import ProtectedError
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Aprendiz, Curso, Inscripcion, Profesor
from .serializers import AprendizSerializer, CursoSerializer, ProfesorSerializer


@api_view(["GET"])
def health_check(request):
    return Response(
        {
            "status": "ok",
            "mensaje": "API de Gestión Académica con Django y PostgreSQL funcionando",
        }
    )


class ProfesorViewSet(viewsets.ModelViewSet):
    queryset = Profesor.objects.all()
    serializer_class = ProfesorSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        documento = self.request.query_params.get("documento")
        codigo = self.request.query_params.get("codigo")
        if documento:
            queryset = queryset.filter(documento__iexact=documento.strip())
        if codigo:
            queryset = queryset.filter(codigo__iexact=codigo.strip())
        return queryset

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"error": "No se puede eliminar el profesor porque tiene cursos asignados."},
                status=status.HTTP_409_CONFLICT,
            )


class AprendizViewSet(viewsets.ModelViewSet):
    queryset = Aprendiz.objects.all()
    serializer_class = AprendizSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        documento = self.request.query_params.get("documento")
        if documento:
            queryset = queryset.filter(documento__iexact=documento.strip())
        return queryset

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"error": "No se puede eliminar el aprendiz porque tiene inscripciones registradas."},
                status=status.HTTP_409_CONFLICT,
            )


class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.select_related("profesor").all()
    serializer_class = CursoSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        codigo = self.request.query_params.get("codigo")
        modalidad = self.request.query_params.get("modalidad")
        profesor = self.request.query_params.get("profesor")
        if codigo:
            queryset = queryset.filter(codigo__iexact=codigo.strip())
        if modalidad:
            queryset = queryset.filter(modalidad__iexact=modalidad.strip())
        if profesor:
            queryset = queryset.filter(profesor_id=profesor.strip())
        return queryset

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"error": "No se puede eliminar el curso porque tiene inscripciones registradas."},
                status=status.HTTP_409_CONFLICT,
            )


@api_view(["GET"])
def cursos_por_profesor(request, profesor_id):
    try:
        profesor = Profesor.objects.get(pk=profesor_id)
    except Profesor.DoesNotExist:
        return Response(
            {"error": "No se encontró el profesor."},
            status=status.HTTP_404_NOT_FOUND,
        )
    cursos = profesor.cursos.select_related("profesor").all()
    return Response(
        {
            "profesor": ProfesorSerializer(profesor).data,
            "cursos": CursoSerializer(cursos, many=True).data,
        }
    )


@api_view(["GET"])
def cursos_por_aprendiz(request, aprendiz_id):
    try:
        aprendiz = Aprendiz.objects.get(pk=aprendiz_id)
    except Aprendiz.DoesNotExist:
        return Response(
            {"error": "No se encontró el aprendiz."},
            status=status.HTTP_404_NOT_FOUND,
        )
    inscripciones = (
        Inscripcion.objects.select_related("curso", "curso__profesor")
        .filter(aprendiz=aprendiz)
    )
    cursos = [
        {
            "id_inscripciones": ins.id_inscripciones,
            "fecha": ins.fecha.isoformat(),
            "estado": ins.estado,
            "curso": CursoSerializer(ins.curso).data,
        }
        for ins in inscripciones
    ]
    return Response(
        {
            "aprendiz": AprendizSerializer(aprendiz).data,
            "cursos": cursos,
        }
    )


@api_view(["GET"])
def aprendices_por_curso(request, curso_id):
    try:
        curso = Curso.objects.select_related("profesor").get(pk=curso_id)
    except Curso.DoesNotExist:
        return Response(
            {"error": "No se encontró el curso."},
            status=status.HTTP_404_NOT_FOUND,
        )
    inscripciones = Inscripcion.objects.select_related("aprendiz").filter(curso=curso)
    aprendices = [
        {
            "id_inscripciones": ins.id_inscripciones,
            "fecha": ins.fecha.isoformat(),
            "estado": ins.estado,
            "aprendiz": AprendizSerializer(ins.aprendiz).data,
        }
        for ins in inscripciones
    ]
    return Response(
        {
            "curso": CursoSerializer(curso).data,
            "aprendices": aprendices,
        }
    )
