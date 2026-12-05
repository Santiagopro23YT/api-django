from rest_framework import serializers

from .models import Aprendiz, Curso, Profesor


def _validar_texto_obligatorio(valor, etiqueta):
    texto = valor.strip()
    if not texto:
        raise serializers.ValidationError(f"El campo {etiqueta} es obligatorio.")
    return texto


class ProfesorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profesor
        fields = [
            "id_profesores",
            "nombre",
            "documento",
            "edad",
            "profesion",
            "codigo",
            "especialidad",
            "creado_en",
        ]
        read_only_fields = ["id_profesores", "creado_en"]

    def validate_nombre(self, value):
        return _validar_texto_obligatorio(value, "nombre")

    def validate_documento(self, value):
        return _validar_texto_obligatorio(value, "documento")

    def validate_profesion(self, value):
        return _validar_texto_obligatorio(value, "profesion")

    def validate_codigo(self, value):
        return _validar_texto_obligatorio(value, "codigo")

    def validate_especialidad(self, value):
        return _validar_texto_obligatorio(value, "especialidad")

    def validate_edad(self, value):
        if value <= 0:
            raise serializers.ValidationError("La edad debe ser mayor que cero.")
        return value


class AprendizSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aprendiz
        fields = [
            "id_aprendices",
            "nombre",
            "documento",
            "edad",
            "contacto",
            "creado_en",
        ]
        read_only_fields = ["id_aprendices", "creado_en"]

    def validate_nombre(self, value):
        return _validar_texto_obligatorio(value, "nombre")

    def validate_documento(self, value):
        return _validar_texto_obligatorio(value, "documento")

    def validate_contacto(self, value):
        return _validar_texto_obligatorio(value, "contacto")

    def validate_edad(self, value):
        if value <= 0:
            raise serializers.ValidationError("La edad debe ser mayor que cero.")
        return value


class CursoSerializer(serializers.ModelSerializer):
    profesor_nombre = serializers.CharField(source="profesor.nombre", read_only=True)

    class Meta:
        model = Curso
        fields = [
            "id_cursos",
            "profesor",
            "profesor_nombre",
            "codigo",
            "nombre",
            "descripcion",
            "duracion_horas",
            "modalidad",
            "creado_en",
        ]
        read_only_fields = ["id_cursos", "profesor_nombre", "creado_en"]

    def validate_codigo(self, value):
        return _validar_texto_obligatorio(value, "codigo")

    def validate_nombre(self, value):
        return _validar_texto_obligatorio(value, "nombre")

    def validate_descripcion(self, value):
        return _validar_texto_obligatorio(value, "descripcion")

    def validate_duracion_horas(self, value):
        if value <= 0:
            raise serializers.ValidationError("La duración en horas debe ser mayor que cero.")
        return value
