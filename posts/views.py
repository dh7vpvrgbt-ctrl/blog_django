from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def inicio(request):
    """Muestra la página de inicio con los últimos 3 posts publicados."""
    ultimos_posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")[:3]
    context = {
        "posts": ultimos_posts,
    }
    return render(request, "posts/inicio.html", context)


def acerca(request):
    """Muestra la página "Acerca de" con información del autor y del sitio."""
    return render(request, "posts/acerca.html")


# ---------- CRUD de posts ----------

def lista_posts(request):
    """READ (listar): todos los posts publicados, del más nuevo al más viejo."""
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    context = {
        "posts": posts,
    }
    return render(request, "posts/lista_posts.html", context)


def detalle_post(request, pk):
    """READ (detalle): un post por su número (pk). Si no existe, error 404."""
    post = get_object_or_404(Post, pk=pk)
    return render(request, "posts/detalle_post.html", {"post": post})


def crear_post(request):
    """CREATE: muestra el formulario vacío (GET) y guarda el post nuevo (POST)."""
    if request.method == "POST":
        # request.POST trae los textos y request.FILES trae la imagen
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            return redirect("posts:detalle_post", pk=post.pk)
    else:
        form = PostForm()
    context = {
        "form": form,
        "titulo_pagina": "Crear post",
    }
    return render(request, "posts/post_form.html", context)


def editar_post(request, pk):
    """UPDATE: el mismo formulario, pero cargado con los datos del post."""
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        # instance=post hace que se actualice ese post en lugar de crear otro
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect("posts:detalle_post", pk=post.pk)
    else:
        form = PostForm(instance=post)
    context = {
        "form": form,
        "post": post,
        "titulo_pagina": "Editar post",
    }
    return render(request, "posts/post_form.html", context)


def eliminar_post(request, pk):
    """DELETE: primero pide confirmación (GET) y recién borra con el botón (POST)."""
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        post.delete()
        return redirect("posts:lista_posts")
    return render(request, "posts/post_confirm_delete.html", {"post": post})
