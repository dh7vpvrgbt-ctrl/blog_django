from django.contrib import admin

from .models import Post


class PostAdmin(admin.ModelAdmin):
    """Configura cómo se ve el modelo Post en el panel /admin/."""

    # Columnas del listado de posts
    list_display = ("titulo", "autor", "estado", "fecha_creacion")
    # Filtro lateral por estado
    list_filter = ("estado",)
    # Buscador por título y autor
    search_fields = ("titulo", "autor")


admin.site.register(Post, PostAdmin)
