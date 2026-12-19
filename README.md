# Blog Django

Blog web desarrollado con Django: publicaciones con imagen que se crean, editan y borran desde el sitio.

## Descripción

Este repositorio contiene la estructura inicial de un proyecto Django para construir un blog.
Incluye la configuración base del proyecto (`blog_project`) y una aplicación llamada `posts`.

El sitio tiene páginas HTML (Inicio, Posts y Acerca de) armadas con templates que heredan de un layout base, un menú de navegación y estilos CSS cargados como archivos estáticos.

Las publicaciones se guardan en una base de datos SQLite con el modelo `Post`. Se pueden crear, ver, editar y borrar desde el propio sitio (CRUD) o desde el panel de administración de Django (`/admin/`), y cada post puede tener una imagen opcional. La página de listado y la de inicio las consultan con el ORM y muestran solo las que tienen estado "Publicado".

## Tecnologías

- Python 3.10 o superior (probado con Python 3.13)
- Django 5.2 (versión exacta en `requirements.txt`)
- Pillow 13 (necesario para el campo `ImageField`; instalado con `pip install Pillow` y agregado a `requirements.txt` con `pip freeze > requirements.txt`)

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
- Crear post: http://127.0.0.1:8000/posts/crear/
- Acerca de: http://127.0.0.1:8000/acerca/
- Panel de administración: http://127.0.0.1:8000/admin/

Para detener el servidor, presionar `Ctrl + C`.

## CRUD de posts (desde el sitio)

| Operación | URL | View | Template |
|---|---|---|---|
| Listar | `/posts/` | `lista_posts` | `lista_posts.html` |
| Ver detalle | `/posts/<id>/` | `detalle_post` | `detalle_post.html` |
| Crear | `/posts/crear/` | `crear_post` | `post_form.html` |
| Editar | `/posts/<id>/editar/` | `editar_post` | `post_form.html` (el mismo formulario, con los datos cargados) |
| Eliminar | `/posts/<id>/eliminar/` | `eliminar_post` | `post_confirm_delete.html` (pide confirmación antes de borrar) |

- El formulario es `PostForm` en `posts/forms.py`, un `forms.ModelForm` basado en `Post` con los campos `titulo`, `contenido`, `autor`, `estado` e `imagen`.
- Las views son funciones. Al crear y editar se arma el formulario con `PostForm(request.POST, request.FILES)`: `request.FILES` es lo que trae la imagen.
- Después de crear o editar, el sitio redirige al detalle del post; después de eliminar, al listado.
- El listado muestra solo los publicados. Un post en Borrador o Archivado se ve en su página de detalle (a la que redirige al guardarlo) y en el admin.

## Manejo de imágenes

1. **Modelo:** `Post` tiene `imagen = models.ImageField(upload_to='posts/', null=True, blank=True)`. Es opcional (`null=True, blank=True`) y las imágenes se guardan en `media/posts/`. La migración es `posts/migrations/0002_post_imagen.py`.
2. **Dependencia nueva:** Pillow (`pip install Pillow`), que Django necesita para trabajar con `ImageField`. Está en `requirements.txt`.
3. **Configuración (`blog_project/settings.py`):** `MEDIA_URL = '/media/'` (dirección desde la que se ven) y `MEDIA_ROOT = BASE_DIR / 'media'` (carpeta donde se guardan).
4. **Servir las imágenes en desarrollo (`blog_project/urls.py`):** con `DEBUG = True` se suma `static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)` a las rutas.
5. **Formulario HTML:** en `post_form.html` la etiqueta es `<form method="post" enctype="multipart/form-data">`; sin `enctype` la imagen llega vacía.
6. **Templates:** el listado y el detalle usan `{% if post.imagen %}` antes de `post.imagen.url`, así un post sin imagen no rompe la página (el detalle muestra "Este post no tiene imagen.").

La carpeta `media/` no se sube al repositorio (está en `.gitignore`): se crea sola cuando se sube la primera imagen.

### Cómo probar la carga de imágenes

1. `python manage.py migrate` y `python manage.py runserver`.
2. Entrar a http://127.0.0.1:8000/posts/crear/, completar los campos, elegir una imagen (JPG o PNG), estado **Publicado**, y apretar **Guardar**.
3. El sitio abre el detalle del post con la imagen. Aparece también en `media/posts/` y en el listado.
4. Crear otro post **sin** imagen: el detalle muestra "Este post no tiene imagen." y no da error.
5. En el detalle, **Editar** y elegir otra imagen: se reemplaza. **Eliminar** muestra la confirmación y, al confirmar, vuelve al listado.

### Pruebas automáticas

`python manage.py test` corre 7 pruebas en `posts/tests.py`: que `/posts/` muestre solo los publicados (un post borrador, uno publicado y uno archivado), listar, detalle sin imagen, `enctype` en el formulario, crear con y sin imagen, editar cambiando la imagen y eliminar con confirmación). Usan una base y una carpeta media temporales.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── media/             # imágenes subidas (se crea sola, no se sube)
├── blog_project/      # configuración del proyecto
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── posts/             # app principal del blog
    ├── models.py      # modelo Post (titulo, contenido, autor, fecha_creacion, estado, imagen)
    ├── forms.py       # PostForm (ModelForm) para crear y editar
    ├── admin.py       # registro de Post en el admin con PostAdmin
    ├── migrations/
    │   ├── 0001_initial.py      # crea la tabla de Post
    │   └── 0002_post_imagen.py  # agrega el campo imagen
    ├── urls.py        # rutas de la app (inicio, acerca y CRUD de posts)
    ├── views.py       # views del sitio y del CRUD
    ├── tests.py       # pruebas automáticas del CRUD
    ├── templates/
    │   └── posts/
    │       ├── base.html     # layout con menú y {% block content %}
    │       ├── inicio.html   # extiende base.html, muestra los últimos posts
    │       ├── lista_posts.html  # recorre los posts con {% for post in posts %}
    │       ├── detalle_post.html # un post completo, con imagen si tiene
    │       ├── post_form.html    # formulario de crear/editar (multipart/form-data)
    │       ├── post_confirm_delete.html  # confirmación de borrado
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
| `imagen` | `ImageField` | opcional, `upload_to='posts/'` (se guarda en `media/posts/`) |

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
| Campo `imagen` (`ImageField`) | `posts/models.py` + `0002_post_imagen.py` | `python manage.py migrate` aplica la migración |
| Pillow en `requirements.txt` | `requirements.txt` | `pip install -r requirements.txt` lo instala |
| `MEDIA_URL` y `MEDIA_ROOT` | `blog_project/settings.py` | las imágenes subidas se guardan en `media/posts/` |
| Media servida en desarrollo | `blog_project/urls.py` | la imagen se ve en el detalle del post |
| `PostForm(forms.ModelForm)` con titulo, contenido, autor, estado e imagen | `posts/forms.py` | `/posts/crear/` muestra esos 5 campos |
| Vistas y URLs de listar, detalle, crear, editar y eliminar | `posts/views.py`, `posts/urls.py` | ver la tabla "CRUD de posts" |
| `request.FILES` al crear y editar | `crear_post` y `editar_post` en `posts/views.py` | crear un post con imagen y verla en el detalle |
| `enctype="multipart/form-data"` | `posts/templates/posts/post_form.html` | ver el código fuente del formulario |
| Imagen en el template solo si existe | `lista_posts.html` y `detalle_post.html` | un post sin imagen no da error |
| Eliminar con confirmación | `post_confirm_delete.html` | `/posts/<id>/eliminar/` pregunta antes de borrar |

## Configuración

- Idioma: `es-ar`
- Zona horaria: `America/Argentina/Buenos_Aires`

## Aplicaciones

- `posts`: aplicación que maneja las publicaciones del blog (modelo, admin, CRUD e imágenes). Está registrada en `INSTALLED_APPS` como `posts.apps.PostsConfig`.

## Autor

Jerónimo Cejas Maurette · Diplomatura en Inteligencia Artificial de Coderhouse (materia Python, comisión 105555).
