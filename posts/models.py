from django.db import models


class Post(models.Model):
    """Una publicación del blog guardada en la base de datos."""

    # Opciones del campo estado: (valor que se guarda, texto que se muestra)
    BORRADOR = "borrador"
    PUBLICADO = "publicado"
    ARCHIVADO = "archivado"
    ESTADOS = [
        (BORRADOR, "Borrador"),
        (PUBLICADO, "Publicado"),
        (ARCHIVADO, "Archivado"),
    ]

    titulo = models.CharField("título", max_length=200)
    contenido = models.TextField("contenido")
    autor = models.CharField("autor", max_length=100)
    # auto_now_add=True: Django completa la fecha solo, al crear el post
    fecha_creacion = models.DateTimeField("fecha de creación", auto_now_add=True)
    estado = models.CharField("estado", max_length=10, choices=ESTADOS, default=BORRADOR)
    # Imagen opcional del post: se guarda en media/posts/ (necesita Pillow)
    imagen = models.ImageField(upload_to='posts/', null=True, blank=True)

    class Meta:
        verbose_name = "post"
        verbose_name_plural = "posts"

    def __str__(self):
        """Cada post se muestra por su título (por ejemplo, en el admin)."""
        return self.titulo
