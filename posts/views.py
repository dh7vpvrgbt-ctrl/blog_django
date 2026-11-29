from django.shortcuts import render


def inicio(request):
    """Muestra la página de inicio del blog."""
    return render(request, "posts/inicio.html")


def acerca(request):
    """Muestra la página "Acerca de" con información del autor y del sitio."""
    return render(request, "posts/acerca.html")
