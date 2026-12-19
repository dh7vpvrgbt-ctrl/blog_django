"""Pruebas automáticas del CRUD de posts con imágenes.

Se corren con:  python manage.py test
Usan una base de datos y una carpeta media temporales: no tocan db.sqlite3 ni media/.
"""

import shutil
import tempfile
from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Post

MEDIA_TEMPORAL = tempfile.mkdtemp()


def imagen_de_prueba(nombre="prueba.png"):
    """Crea una imagen PNG chiquita en memoria para simular una subida."""
    archivo = BytesIO()
    Image.new("RGB", (10, 10), "blue").save(archivo, "PNG")
    return SimpleUploadedFile(nombre, archivo.getvalue(), content_type="image/png")


@override_settings(MEDIA_ROOT=MEDIA_TEMPORAL)
class CrudPostTests(TestCase):

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(MEDIA_TEMPORAL, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        self.post = Post.objects.create(
            titulo="Post sin imagen", contenido="Texto", autor="Jeronimo", estado="publicado"
        )

    def test_listar_y_detalle_sin_imagen(self):
        respuesta = self.client.get(reverse("posts:lista_posts"))
        self.assertContains(respuesta, "Post sin imagen")
        respuesta = self.client.get(reverse("posts:detalle_post", args=[self.post.pk]))
        self.assertContains(respuesta, "Este post no tiene imagen.")

    def test_formulario_tiene_enctype(self):
        respuesta = self.client.get(reverse("posts:crear_post"))
        self.assertContains(respuesta, 'enctype="multipart/form-data"')

    def test_crear_post_con_imagen(self):
        datos = {"titulo": "Con imagen", "contenido": "Hola", "autor": "Jeronimo",
                 "estado": "publicado", "imagen": imagen_de_prueba()}
        respuesta = self.client.post(reverse("posts:crear_post"), datos)
        nuevo = Post.objects.get(titulo="Con imagen")
        self.assertRedirects(respuesta, reverse("posts:detalle_post", args=[nuevo.pk]))
        self.assertTrue(nuevo.imagen.name.startswith("posts/"))
        detalle = self.client.get(reverse("posts:detalle_post", args=[nuevo.pk]))
        self.assertContains(detalle, nuevo.imagen.url)

    def test_crear_post_sin_imagen(self):
        datos = {"titulo": "Sin foto", "contenido": "Hola", "autor": "Jeronimo", "estado": "borrador"}
        self.client.post(reverse("posts:crear_post"), datos)
        self.assertFalse(Post.objects.get(titulo="Sin foto").imagen)

    def test_editar_post_y_cambiar_imagen(self):
        datos = {"titulo": "Editado", "contenido": "Nuevo texto", "autor": "Jeronimo",
                 "estado": "publicado", "imagen": imagen_de_prueba("nueva.png")}
        self.client.post(reverse("posts:editar_post", args=[self.post.pk]), datos)
        self.post.refresh_from_db()
        self.assertEqual(self.post.titulo, "Editado")
        self.assertIn("nueva", self.post.imagen.name)

    def test_eliminar_pide_confirmacion(self):
        url = reverse("posts:eliminar_post", args=[self.post.pk])
        respuesta = self.client.get(url)
        self.assertContains(respuesta, "Seguro que querés eliminar")
        self.assertTrue(Post.objects.filter(pk=self.post.pk).exists())
        respuesta = self.client.post(url)
        self.assertRedirects(respuesta, reverse("posts:lista_posts"))
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())


class ListaSoloPublicadosTests(TestCase):
    """Sugerencia de Ticher en la PE9: comprobar que /posts/ muestra solo los publicados."""

    def test_lista_muestra_solo_publicados(self):
        # Un post de cada estado, como los que se cargan desde /admin
        Post.objects.create(titulo="Post borrador", contenido="Texto", autor="Jeronimo", estado="borrador")
        Post.objects.create(titulo="Post publicado", contenido="Texto", autor="Jeronimo", estado="publicado")
        Post.objects.create(titulo="Post archivado", contenido="Texto", autor="Jeronimo", estado="archivado")

        respuesta = self.client.get(reverse("posts:lista_posts"))

        # En el contexto solo viaja el publicado
        self.assertEqual([p.titulo for p in respuesta.context["posts"]], ["Post publicado"])
        self.assertContains(respuesta, "Post publicado")
        self.assertNotContains(respuesta, "Post borrador")
        self.assertNotContains(respuesta, "Post archivado")
