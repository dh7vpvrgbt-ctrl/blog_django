from django.urls import path

from . import views

# Espacio de nombres de la app: en los templates se usa {% url 'posts:inicio' %}
app_name = "posts"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("acerca/", views.acerca, name="acerca"),
    # CRUD de posts
    path("posts/", views.lista_posts, name="lista_posts"),                    # listar
    path("posts/crear/", views.crear_post, name="crear_post"),                # crear
    path("posts/<int:pk>/", views.detalle_post, name="detalle_post"),         # ver detalle
    path("posts/<int:pk>/editar/", views.editar_post, name="editar_post"),    # editar
    path("posts/<int:pk>/eliminar/", views.eliminar_post, name="eliminar_post"),  # borrar
]
