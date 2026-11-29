# Blog Django

Proyecto base de un blog web desarrollado con Django.

## Descripción

Este repositorio contiene la estructura inicial de un proyecto Django para construir un blog.
Incluye la configuración base del proyecto (`blog_project`) y una aplicación llamada `posts`.

El sitio ya tiene dos páginas HTML (Inicio y Acerca de) armadas con templates que heredan de un layout base, un menú de navegación y estilos CSS cargados como archivos estáticos. Todavía no usa modelos ni base de datos.

## Tecnologías

- Python 3.10 o superior (probado con Python 3.13)
- Django 5.2 (versión exacta en `requirements.txt`)

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/dh7vpvrgbt-ctrl/blog_django.git
```

Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

Crear el entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual:

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Levantar el servidor de desarrollo:

```bash
python manage.py runserver
```

Abrir en el navegador:

- Inicio: http://127.0.0.1:8000/
- Acerca de: http://127.0.0.1:8000/acerca/

Para detener el servidor, presionar `Ctrl + C`.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── blog_project/      # configuración del proyecto
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── posts/             # app principal del blog
    ├── urls.py        # rutas de la app (inicio y acerca)
    ├── views.py       # views que usan render()
    ├── templates/
    │   └── posts/
    │       ├── base.html     # layout con menú y {% block content %}
    │       ├── inicio.html   # extiende base.html
    │       └── acerca.html   # extiende base.html
    └── static/
        └── posts/
            └── css/
                └── estilos.css
```

## Flujo de una página

`blog_project/urls.py` incluye `posts/urls.py` con `include()`. Cada ruta llama a una view de `posts/views.py`, que devuelve su template con `render()`. Los templates heredan de `base.html`, que carga `estilos.css` con `{% load static %}` y `{% static 'posts/css/estilos.css' %}`.

## Configuración

- Idioma: `es-ar`
- Zona horaria: `America/Argentina/Buenos_Aires`

## Aplicaciones

- `posts`: aplicación inicial para manejar las publicaciones del blog. Está registrada en `INSTALLED_APPS` como `posts.apps.PostsConfig`.
