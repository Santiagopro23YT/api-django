from datetime import date
from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Persona(models.Model):
    nombre = models.CharField(max_length=120)
    documento = models.CharField(max_length=30, unique=True)
    edad = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True
        ordering = ["nombre"]


class Profesor(Persona):
    profesion = models.CharField(max_length=120)
    codigo = models.CharField(max_length=30, unique=True)
    especialidad = models.CharField(max_length=120)

    class Meta:
        db_table = "profesores"
        verbose_name = "Profesor"
        verbose_name_plural = "Profesores"
        ordering = ["nombre"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(edad__gt=0),
                name="ck_profesores_edad_positiva",
            ),
        ]

    def __str__(self):
        return f"Profesor {self.nombre} ({self.codigo})"


class Aprendiz(Persona):
    contacto = models.CharField(max_length=120)

    class Meta:
        db_table = "aprendices"
        verbose_name = "Aprendiz"
        verbose_name_plural = "Aprendices"
        ordering = ["nombre"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(edad__gt=0),
                name="ck_aprendices_edad_positiva",
            ),
        ]

    def __str__(self):
        return f"Aprendiz {self.nombre} ({self.documento})"


class Curso(models.Model):
    class Modalidad(models.TextChoices):
        TITULADA = "Formación titulada", "Formación titulada"
        COMPLEMENTARIA = "Formación complementaria", "Formación complementaria"

    codigo = models.CharField(max_length=30, unique=True)
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    duracion_horas = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    modalidad = models.CharField(max_length=40, choices=Modalidad.choices)
    profesor = models.ForeignKey(
        Profesor,
        on_delete=models.PROTECT,
        related_name="cursos",
    )
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "cursos"
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ["codigo"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(duracion_horas__gt=0),
                name="ck_cursos_duracion_positiva",
            ),
        ]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Inscripcion(models.Model):
    class Estado(models.TextChoices):
        ACTIVA = "Activa", "Activa"
        RETIRADA = "Retirada", "Retirada"
        FINALIZADA = "Finalizada", "Finalizada"

    MINIMO_CALIFICACIONES = 3
    NOTA_APROBACION = Decimal("3.0")

    aprendiz = models.ForeignKey(
        Aprendiz,
        on_delete=models.PROTECT,
        related_name="inscripciones",
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.PROTECT,
        related_name="inscripciones",
    )
    fecha = models.DateField(default=date.today)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.ACTIVA,
    )
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "inscripciones"
        verbose_name = "Inscripción"
        verbose_name_plural = "Inscripciones"
        ordering = ["-fecha", "-id"]
        constraints = [
            models.UniqueConstraint(
                fields=["aprendiz", "curso"],
                name="uq_inscripcion_aprendiz_curso",
            ),
        ]

    def promedio(self):
        notas = list(self.calificaciones.values_list("valor", flat=True))
        if len(notas) < self.MINIMO_CALIFICACIONES:
            return None
        return (sum(notas) / Decimal(len(notas))).quantize(Decimal("0.01"))

    def evaluar(self):
        promedio = self.promedio()
        if promedio is None:
            return None, "Pendiente"
        resultado = "Aprobado" if promedio >= self.NOTA_APROBACION else "Reprobado"
        return promedio, resultado

    def resultado(self):
        _, estado_resultado = self.evaluar()
        return estado_resultado

    def __str__(self):
        return f"{self.aprendiz.documento} -> {self.curso.codigo} ({self.estado})"


class Calificacion(models.Model):
    inscripcion = models.ForeignKey(
        Inscripcion,
        on_delete=models.CASCADE,
        related_name="calificaciones",
    )
    valor = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        validators=[
            MinValueValidator(Decimal("0.00")),
            MaxValueValidator(Decimal("5.00")),
        ],
    )
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "calificaciones"
        verbose_name = "Calificación"
        verbose_name_plural = "Calificaciones"
        ordering = ["id"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(valor__gte=Decimal("0.00"))
                & models.Q(valor__lte=Decimal("5.00")),
                name="ck_calificaciones_rango_valido",
            ),
        ]

    def __str__(self):
        return f"{self.inscripcion} - Nota: {self.valor}"
