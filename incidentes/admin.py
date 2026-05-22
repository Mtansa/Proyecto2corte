from django.contrib import admin
from .models import (
    Categoria,
    Evidencia,
    Etiqueta,
    Incidente,
    PerfilUsuario,
    Seguimiento,
    Usuario,
)


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "rol", "activo", "created_at")
    list_filter = ("rol", "activo")
    search_fields = ("nombre", "email")


@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ("usuario", "telefono", "area", "cargo")
    search_fields = ("usuario__nombre", "area", "cargo")


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "activa", "created_at")
    list_filter = ("activa",)
    search_fields = ("nombre",)


@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "created_at")
    search_fields = ("nombre",)


@admin.register(Incidente)
class IncidenteAdmin(admin.ModelAdmin):
    list_display = (
        "id", "titulo", "categoria", "estado",
        "severidad", "reportante", "analista", "fecha_reporte"
    )
    list_filter = ("estado", "severidad", "categoria")
    search_fields = (
        "titulo", "descripcion",
        "reportante__nombre", "analista__nombre"
    )
    filter_horizontal = ("etiquetas",)


@admin.register(Seguimiento)
class SeguimientoAdmin(admin.ModelAdmin):
    list_display = ("id", "incidente", "usuario", "tipo_accion", "fecha_registro")
    list_filter = ("tipo_accion",)
    search_fields = ("comentario", "usuario__nombre")


@admin.register(Evidencia)
class EvidenciaAdmin(admin.ModelAdmin):
    list_display = ("id", "seguimiento", "tipo", "nombre_archivo", "fecha_carga")
    list_filter = ("tipo",)
    search_fields = ("nombre_archivo", "enlace")