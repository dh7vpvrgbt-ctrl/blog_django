from django.urls import path

from . import views

# Espacio de nombres de la app: en los templates se usa {% url 'posts:inicio' %}
app_name = "posts"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("posts/", views.lista_posts, name="lista_posts"),
    path("acerca/", views.acerca, name="acerca"),
]
