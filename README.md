# Blog Django

Proyecto base de un blog web desarrollado con Django.

## Descripción

Este repositorio contiene la estructura inicial de un proyecto Django para construir un blog.
Incluye la configuración base del proyecto (`blog_project`) y una aplicación llamada `posts`.

El sitio tiene páginas HTML (Inicio, Posts y Acerca de) armadas con templates que heredan de un layout base, un menú de navegación y estilos CSS cargados como archivos estáticos.

Las publicaciones se guardan en una base de datos SQLite con el modelo `Post` y se cargan desde el panel de administración de Django (`/admin/`). La página de listado y la de inicio las consultan con el ORM y muestran solo las que tienen estado "Publicado".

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

Crear las tablas de la base de datos (aplica las migraciones incluidas en el repositorio y crea `db.sqlite3`):

```bash
python manage.py migrate
```

## Panel de administración

Crear un superusuario (pide nombre de usuario, email y contraseña):

```bash
python manage.py createsuperuser
```

Levantar el servidor y entrar a http://127.0.0.1:8000/admin/ con ese usuario. En la sección **Posts** se pueden crear, editar y borrar publicaciones. El listado muestra las columnas título, autor, estado y fecha de creación, con filtro por estado y buscador.

Solo los posts con estado **Publicado** aparecen en el sitio; los que están en **Borrador** o **Archivado** quedan visibles únicamente en el admin.

## Ejecución

Levantar el servidor de desarrollo:

```bash
python manage.py runserver
```

Abrir en el navegador:

- Inicio (últimos 3 posts publicados): http://127.0.0.1:8000/
- Posts (todos los publicados): http://127.0.0.1:8000/posts/
- Acerca de: http://127.0.0.1:8000/acerca/
- Panel de administración: http://127.0.0.1:8000/admin/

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
    ├── models.py      # modelo Post (titulo, contenido, autor, fecha_creacion, estado)
    ├── admin.py       # registro de Post en el admin con PostAdmin
    ├── migrations/
    │   └── 0001_initial.py   # crea la tabla de Post
    ├── urls.py        # rutas de la app (inicio, lista de posts y acerca)
    ├── views.py       # views que consultan Post con el ORM y usan render()
    ├── templates/
    │   └── posts/
    │       ├── base.html     # layout con menú y {% block content %}
    │       ├── inicio.html   # extiende base.html, muestra los últimos posts
    │       ├── lista_posts.html  # recorre los posts con {% for post in posts %}
    │       └── acerca.html   # extiende base.html
    └── static/
        └── posts/
            └── css/
                └── estilos.css
```

## Flujo de una página

`blog_project/urls.py` incluye `posts/urls.py` con `include()`. Cada ruta llama a una view de `posts/views.py`, que devuelve su template con `render()`. Los templates heredan de `base.html`, que carga `estilos.css` con `{% load static %}` y `{% static 'posts/css/estilos.css' %}`.

`posts/urls.py` define `app_name = "posts"` (espacio de nombres), así que en los templates los links se escriben como `{% url 'posts:inicio' %}`, `{% url 'posts:lista_posts' %}` y `{% url 'posts:acerca' %}`.

## Modelo Post

| Campo | Tipo | Detalle |
|---|---|---|
| `titulo` | `CharField` | hasta 200 caracteres |
| `contenido` | `TextField` | texto del post |
| `autor` | `CharField` | hasta 100 caracteres |
| `fecha_creacion` | `DateTimeField` | `auto_now_add=True`, se completa sola |
| `estado` | `CharField` con `choices` | Borrador, Publicado o Archivado (por defecto Borrador) |

`__str__` devuelve el título, así cada post se ve por su nombre en el admin.

La view `lista_posts` consulta los posts con `Post.objects.filter(estado="publicado").order_by("-fecha_creacion")` y los envía al template en el contexto como `posts`.

`db.sqlite3` no se sube al repositorio (está en `.gitignore`): se crea de nuevo con `python manage.py migrate`.

## Cómo verificar cada requisito

| Requisito | Dónde está | Cómo comprobarlo |
|---|---|---|
| App `posts` en `INSTALLED_APPS` | `blog_project/settings.py` | `python manage.py check` no muestra errores |
| Modelo `Post` con `titulo`, `contenido`, `autor`, `fecha_creacion` y `estado` | `posts/models.py` | ver la tabla "Modelo Post" |
| `fecha_creacion` con `auto_now_add=True` | `posts/models.py` | al crear un post en el admin la fecha se completa sola |
| `__str__` devuelve el título | `posts/models.py` | en `/admin/` cada post aparece por su título |
| Migraciones generadas | `posts/migrations/0001_initial.py` | `python manage.py makemigrations --check` responde "No changes detected" |
| Migraciones aplicadas y `db.sqlite3` | se crea al correr `migrate` | `python manage.py migrate` y aparece `db.sqlite3` en la raíz (no se sube, está en `.gitignore`) |
| `Post` registrado con `PostAdmin(admin.ModelAdmin)` | `posts/admin.py` | en `/admin/` › Posts se ven las columnas título, autor, estado y fecha de creación |
| Superusuario y acceso al admin | se crea en cada máquina | `python manage.py createsuperuser` y entrar a http://127.0.0.1:8000/admin/ |
| Al menos 3 posts cargados desde el admin | `db.sqlite3` local | cargar 3 posts con estados distintos (por ejemplo, 2 Publicado y 1 Borrador) |
| Consulta con el ORM y contexto | `posts/views.py` (`lista_posts` e `inicio`) | `Post.objects.filter(estado="publicado").order_by("-fecha_creacion")` se pasa como `posts` |
| Bucle `{% for post in posts %}` con título y contenido | `posts/templates/posts/lista_posts.html` | http://127.0.0.1:8000/posts/ muestra solo los publicados, del más nuevo al más viejo |
| Inicio con posts de la base | `posts/templates/posts/inicio.html` | http://127.0.0.1:8000/ muestra los últimos 3 publicados |
| Herencia y estilos | `base.html` + `static/posts/css/estilos.css` | todas las páginas tienen el mismo menú y estilos |

## Configuración

- Idioma: `es-ar`
- Zona horaria: `America/Argentina/Buenos_Aires`

## Aplicaciones

- `posts`: aplicación inicial para manejar las publicaciones del blog. Está registrada en `INSTALLED_APPS` como `posts.apps.PostsConfig`.
