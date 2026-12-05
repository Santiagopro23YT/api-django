from decimal import Decimal

from rest_framework import serializers

from .models import Aprendiz, Calificacion, Curso, Inscripcion, Profesor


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


class InscripcionSerializer(serializers.ModelSerializer):
    aprendiz_nombre = serializers.CharField(source="aprendiz.nombre", read_only=True)
    curso_codigo = serializers.CharField(source="curso.codigo", read_only=True)
    curso_nombre = serializers.CharField(source="curso.nombre", read_only=True)
    promedio = serializers.SerializerMethodField()
    resultado = serializers.SerializerMethodField()

    class Meta:
        model = Inscripcion
        fields = [
            "id_inscripciones",
            "aprendiz",
            "aprendiz_nombre",
            "curso",
            "curso_codigo",
            "curso_nombre",
            "fecha",
            "estado",
            "promedio",
            "resultado",
            "creado_en",
        ]
        read_only_fields = [
            "id_inscripciones",
            "aprendiz_nombre",
            "curso_codigo",
            "curso_nombre",
            "promedio",
            "resultado",
            "creado_en",
        ]

    def get_promedio(self, obj):
        valor = obj.promedio()
        return str(valor) if valor is not None else None

    def get_resultado(self, obj):
        return obj.resultado()

    def validate(self, attrs):
        aprendiz = attrs.get("aprendiz", getattr(self.instance, "aprendiz", None))
        curso = attrs.get("curso", getattr(self.instance, "curso", None))
        if aprendiz and curso:
            qs = Inscripcion.objects.filter(aprendiz=aprendiz, curso=curso)
            if self.instance is not None:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError(
                    {"error": "El aprendiz ya está inscrito en este curso."}
                )
        return attrs


class CalificacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calificacion
        fields = [
            "id_calificaciones",
            "inscripcion",
            "valor",
            "creado_en",
        ]
        read_only_fields = ["id_calificaciones", "creado_en"]

    def validate_valor(self, value):
        if value < Decimal("0.00") or value > Decimal("5.00"):
            raise serializers.ValidationError("La calificación debe estar entre 0.0 y 5.0.")
        return value
