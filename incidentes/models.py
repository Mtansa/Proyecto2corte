from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Usuario(TimeStampedModel):
    class Rol(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        ANALISTA = "ANALISTA", "Analista"
        REPORTANTE = "REPORTANTE", "Reportante"

    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    rol = models.CharField(max_length=20, choices=Rol.choices)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} ({self.rol})"


class PerfilUsuario(TimeStampedModel):
    usuario = models.OneToOneField(
        Usuario,
        on_delete=models.CASCADE,
        related_name="perfil"
    )
    telefono = models.CharField(max_length=20, blank=True)
    area = models.CharField(max_length=100, blank=True)
    cargo = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Perfil de {self.usuario.nombre}"


class Categoria(TimeStampedModel):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    activa = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Etiqueta(TimeStampedModel):
    nombre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nombre


class Incidente(TimeStampedModel):
    class Estado(models.TextChoices):
        ABIERTO = "ABIERTO", "Abierto"
        EN_PROCESO = "EN_PROCESO", "En proceso"
        RESUELTO = "RESUELTO", "Resuelto"
        CERRADO = "CERRADO", "Cerrado"

    class Severidad(models.TextChoices):
        BAJA = "BAJA", "Baja"
        MEDIA = "MEDIA", "Media"
        ALTA = "ALTA", "Alta"
        CRITICA = "CRITICA", "Crítica"

    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_reporte = models.DateTimeField()
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.ABIERTO)
    severidad = models.CharField(max_length=20, choices=Severidad.choices, default=Severidad.MEDIA)
    fecha_cierre = models.DateTimeField(null=True, blank=True)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="incidentes"
    )
    reportante = models.ForeignKey(
        Usuario,
        on_delete=models.PROTECT,
        related_name="incidentes_reportados"
    )
    analista = models.ForeignKey(
        Usuario,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="incidentes_asignados"
    )

    etiquetas = models.ManyToManyField(
        Etiqueta,
        blank=True,
        related_name="incidentes"
    )

    def __str__(self):
        return f"#{self.pk} - {self.titulo}"


class Seguimiento(TimeStampedModel):
    incidente = models.ForeignKey(
        Incidente,
        on_delete=models.CASCADE,
        related_name="seguimientos"
    )
    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.PROTECT,
        related_name="seguimientos"
    )
    comentario = models.TextField()
    tipo_accion = models.CharField(max_length=50)
    fecha_registro = models.DateTimeField()

    def __str__(self):
        return f"Seguimiento {self.pk} - Incidente {self.incidente_id}"


class Evidencia(TimeStampedModel):
    class Tipo(models.TextChoices):
        ARCHIVO = "ARCHIVO", "Archivo"
        ENLACE = "ENLACE", "Enlace"

    seguimiento = models.ForeignKey(
        Seguimiento,
        on_delete=models.CASCADE,
        related_name="evidencias"
    )
    tipo = models.CharField(max_length=20, choices=Tipo.choices)
    archivo = models.FileField(upload_to="evidencias/", null=True, blank=True)
    enlace = models.URLField(blank=True)
    nombre_archivo = models.CharField(max_length=200, blank=True)
    fecha_carga = models.DateTimeField()

    def __str__(self):
        return f"Evidencia {self.pk} - {self.tipo}"