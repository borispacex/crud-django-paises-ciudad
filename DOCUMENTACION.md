# 📚 DOCUMENTACIÓN DETALLADA - CRUD Django

Guía completa para explicar la estructura, implementación y funcionamiento del sistema CRUD de Países y Ciudades.

---

## 📑 Tabla de Contenidos

1. [Descripción General](#descripción-general)
2. [Arquitectura del Proyecto](#arquitectura-del-proyecto)
3. [Estructura de Carpetas y Archivos](#estructura-de-carpetas-y-archivos)
4. [Configuración de la Base de Datos](#configuración-de-la-base-de-datos)
5. [Modelos de Datos](#modelos-de-datos)
6. [Vistas (Views)](#vistas-views)
7. [Rutas (URLs)](#rutas-urls)
8. [Plantillas (Templates)](#plantillas-templates)
9. [Configuración de Django](#configuración-de-django)
10. [Librerías y Dependencias](#librerías-y-dependencias)
11. [Instalación Paso a Paso](#instalación-paso-a-paso)
12. [Migración de Base de Datos](#migración-de-base-de-datos)
13. [Ejecución de la Aplicación](#ejecución-de-la-aplicación)

---

## Descripción General

Este es un sistema **CRUD (Create, Read, Update, Delete)** simple pero funcional desarrollado en **Django 5.0.1** con **PostgreSQL** como base de datos. El proyecto gestiona dos entidades relacionadas:

- **PAÍS**: Entidad padre que representa países
- **CIUDAD**: Entidad hija que pertenece a un país

### Relación entre entidades
```
PAÍS (1) ────┬──── (N) CIUDAD
             │
      Un país puede tener
      múltiples ciudades
```

---

## Arquitectura del Proyecto

### Patrón MVT (Model-View-Template)

Django utiliza el patrón **MVT** (Model-View-Template):

```
┌─────────────────────────────────────────────────────────────────┐
│                         USUARIO (Cliente)                        │
│                              ▲                                   │
│                              │                                   │
│                         REQUEST / RESPONSE                       │
│                              │                                   │
│                              ▼                                   │
├─────────────────────────────────────────────────────────────────┤
│                        DJANGO (Servidor)                         │
│  ┌─────────┐  ┌──────────────┐  ┌──────────────────┐             │
│  │   URLs  │  │    VIEWS     │  │   TEMPLATES      │             │
│  │ (urls.py)│─▶│  (views.py)  │─▶│ (*.html)         │             │
│  └─────────┘  └──────────────┘  └──────────────────┘             │
│       ▲              │                    │                      │
│       │              ▼                    ▼                      │
│       │         ┌──────────────┐   HTML + Datos                  │
│       │         │  MODELS      │                                 │
│       │         │ (models.py)  │                                 │
│       │         └──────────────┘                                 │
│       │              │                                           │
│       │              ▼                                           │
│       └──────────────────────────────────────────┐              │
│                                                  ▼              │
├─────────────────────────────────────────────────────────────────┤
│                    PostgreSQL Database                           │
│                    (tablas: pais, ciudad)                        │
└─────────────────────────────────────────────────────────────────┘
```

---

## Estructura de Carpetas y Archivos

### Árbol completo del proyecto

```
prueba-django/                          ← Carpeta raíz del proyecto
│
├── manage.py                           ← Script principal de Django
├── requirements.txt                    ← Dependencias Python
├── README.md                           ← Documentación principal
├── DOCUMENTACION.md                    ← Este archivo
│
├── config/                             ← Configuración del proyecto
│   ├── __init__.py                    ← Marcador de paquete Python
│   ├── settings.py                    ← Configuraciones principales
│   ├── urls.py                        ← Rutas globales
│   ├── asgi.py                        ← Para despliegue en producción
│   ├── wsgi.py                        ← Para servidores WSGI
│   └── __pycache__/                   ← Archivos compilados (auto)
│
├── crud/                               ← Aplicación Django principal
│   ├── __init__.py                    ← Marcador de paquete
│   ├── admin.py                       ← Configuración del admin
│   ├── apps.py                        ← Configuración de la app
│   ├── models.py                      ← Definición de modelos
│   ├── views.py                       ← Lógica de negocio (vistas)
│   ├── urls.py                        ← Rutas de la aplicación
│   ├── migrations/                    ← Control de versiones de BD
│   │   ├── __init__.py
│   │   ├── 0001_initial.py           ← Primera migración
│   │   └── __pycache__/
│   └── __pycache__/
│
├── templates/                          ← Archivos HTML
│   └── crud/
│       ├── base.html                  ← Template base (heredado)
│       ├── pais_list.html             ← Listar países
│       ├── pais_form.html             ← Formulario crear/editar
│       ├── pais_confirm_delete.html   ← Confirmar eliminar
│       ├── ciudad_list.html           ← Listar ciudades
│       ├── ciudad_form.html           ← Formulario crear/editar
│       └── ciudad_confirm_delete.html ← Confirmar eliminar
│
└── static/                             ← Archivos CSS, JS, imágenes
    └── (vacío inicialmente)
```

### Descripción de cada carpeta

| Carpeta/Archivo | Propósito | Contenido |
|---|---|---|
| `config/` | Configuración global de Django | Settings, URLs maestras |
| `crud/` | Aplicación principal CRUD | Modelos, vistas, URLs específicas |
| `templates/` | Plantillas HTML para la UI | Interfaz de usuario |
| `static/` | Recursos estáticos | CSS, JavaScript, imágenes |
| `migrations/` | Control de versiones de BD | Cambios en estructura de tablas |

---

## Configuración de la Base de Datos

### Conexión a PostgreSQL en Docker

#### 1. Requisitos
- PostgreSQL corriendo en Docker
- Puertos: 5432 (accesible desde localhost)
- Base de datos creada: `dbtest`

#### 2. Credenciales de conexión

```python
# Archivo: config/settings.py (línea ~60)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',  # Motor PostgreSQL
        'NAME': 'dbtest',                            # Nombre BD
        'USER': 'postgres',                          # Usuario
        'PASSWORD': 'password',                      # Contraseña
        'HOST': 'localhost',                         # Host (Docker en local)
        'PORT': '5432',                              # Puerto PostgreSQL
    }
}
```

#### 3. Comando para verificar conexión

```bash
python manage.py dbshell
```

Esto abre una sesión SQL si la conexión es correcta.

#### 4. Docker Compose (ejemplo de configuración)

Si usas Docker Compose, tu archivo sería algo como:

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:16
    environment:
      POSTGRES_DB: dbtest
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

---

## Modelos de Datos

### Archivo: `crud/models.py`

```python
from django.db import models

class Pais(models.Model):
    id = models.AutoField(primary_key=True)
    codigo = models.CharField(max_length=45, unique=True)
    descripcion = models.CharField(max_length=25)
    isActive = models.BooleanField(default=True)

    class Meta:
        db_table = 'pais'
        verbose_name = 'País'
        verbose_name_plural = 'Países'

    def __str__(self):
        return self.descripcion


class Ciudad(models.Model):
    id = models.AutoField(primary_key=True)
    idPais = models.ForeignKey(Pais, on_delete=models.CASCADE, db_column='idPais')
    codigo = models.CharField(max_length=10)
    descripcion = models.CharField(max_length=150)
    isActive = models.BooleanField(default=True)

    class Meta:
        db_table = 'ciudad'
        verbose_name = 'Ciudad'
        verbose_name_plural = 'Ciudades'

    def __str__(self):
        return self.descripcion
```

### Explicación de campos

#### Modelo Pais

| Campo | Tipo | Propósito | Restricciones |
|-------|------|----------|---------------|
| `id` | AutoField | Identificador único | PRIMARY KEY, auto_increment |
| `codigo` | CharField | Código del país (ej: BO) | unique=True (único) |
| `descripcion` | CharField | Nombre del país | max_length=25 |
| `isActive` | BooleanField | Estado activo/inactivo | default=True |

#### Modelo Ciudad

| Campo | Tipo | Propósito | Restricciones |
|-------|------|----------|---------------|
| `id` | AutoField | Identificador único | PRIMARY KEY, auto_increment |
| `idPais` | ForeignKey | Referencia a Pais | CASCADE (si borra país, borra ciudades) |
| `codigo` | CharField | Código de la ciudad | max_length=10 |
| `descripcion` | CharField | Nombre de la ciudad | max_length=150 |
| `isActive` | BooleanField | Estado activo/inactivo | default=True |

### Relación ForeignKey

```python
idPais = models.ForeignKey(
    Pais,                        # Modelo relacionado
    on_delete=models.CASCADE,    # Si borra país, borra ciudades
    db_column='idPais'           # Nombre columna en BD
)
```

**Comportamiento**: Cuando se elimina un país, todas sus ciudades también se eliminan automáticamente.

---

## Vistas (Views)

### Archivo: `crud/views.py`

Las vistas utilizan **Class-Based Views (CBV)** de Django, que son más limpias y mantenibles que las vistas basadas en funciones.

#### Tipos de vistas utilizadas

```python
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

# ListView       → Listar registros (GET)
# CreateView     → Crear registro (GET form + POST guardar)
# UpdateView     → Editar registro (GET form + POST guardar)
# DeleteView     → Eliminar registro (GET confirmación + POST eliminar)
```

### Estructura de cada vista

#### PAÍS - ListadoView

```python
class PaisListView(ListView):
    model = Pais                              # Modelo a usar
    template_name = 'crud/pais_list.html'   # Plantilla HTML
    context_object_name = 'paises'          # Variable en template
    
    # Proporciona: paises = Pais.objects.all()
```

**Flujo**:
1. Usuario accede a `/pais/`
2. Django ejecuta: `Pais.objects.all()`
3. Pasa datos a template como `paises`
4. Template renderiza la lista

#### PAÍS - CreateView

```python
class PaisCreateView(CreateView):
    model = Pais
    template_name = 'crud/pais_form.html'
    fields = ['codigo', 'descripcion', 'isActive']  # Campos del formulario
    success_url = reverse_lazy('pais_list')         # URL después guardar
```

**Flujo**:
1. GET `/pais/create/` → Muestra formulario vacío
2. POST con datos → Valida y guarda en BD
3. Redirige a `pais_list`

#### PAÍS - UpdateView

```python
class PaisUpdateView(UpdateView):
    model = Pais
    template_name = 'crud/pais_form.html'
    fields = ['codigo', 'descripcion', 'isActive']
    success_url = reverse_lazy('pais_list')
```

**Flujo**:
1. GET `/pais/<id>/edit/` → Carga datos existentes en formulario
2. POST con cambios → Valida y actualiza en BD
3. Redirige a `pais_list`

#### PAÍS - DeleteView

```python
class PaisDeleteView(DeleteView):
    model = Pais
    template_name = 'crud/pais_confirm_delete.html'
    success_url = reverse_lazy('pais_list')
```

**Flujo**:
1. GET `/pais/<id>/delete/` → Pide confirmación
2. POST → Elimina el registro
3. Redirige a `pais_list`

### Vistas para Ciudad (similar a Pais)

```python
class CiudadListView(ListView)      # Listar
class CiudadCreateView(CreateView)  # Crear
class CiudadUpdateView(UpdateView)  # Editar
class CiudadDeleteView(DeleteView)  # Eliminar
```

---

## Rutas (URLs)

### Archivo: `crud/urls.py`

```python
from django.urls import path
from .views import (
    PaisListView, PaisCreateView, PaisUpdateView, PaisDeleteView,
    CiudadListView, CiudadCreateView, CiudadUpdateView, CiudadDeleteView
)

urlpatterns = [
    # Rutas PAÍS
    path('pais/', PaisListView.as_view(), name='pais_list'),
    path('pais/create/', PaisCreateView.as_view(), name='pais_create'),
    path('pais/<int:pk>/edit/', PaisUpdateView.as_view(), name='pais_edit'),
    path('pais/<int:pk>/delete/', PaisDeleteView.as_view(), name='pais_delete'),

    # Rutas CIUDAD
    path('ciudad/', CiudadListView.as_view(), name='ciudad_list'),
    path('ciudad/create/', CiudadCreateView.as_view(), name='ciudad_create'),
    path('ciudad/<int:pk>/edit/', CiudadUpdateView.as_view(), name='ciudad_edit'),
    path('ciudad/<int:pk>/delete/', CiudadDeleteView.as_view(), name='ciudad_delete'),
]
```

### Explicación de rutas

| Patrón | Parámetros | Método | Descripción |
|--------|-----------|--------|------------|
| `pais/` | ninguno | GET | Listar países |
| `pais/create/` | ninguno | GET/POST | Crear país |
| `pais/<int:pk>/edit/` | pk (id) | GET/POST | Editar país |
| `pais/<int:pk>/delete/` | pk (id) | GET/POST | Eliminar país |
| `ciudad/` | ninguno | GET | Listar ciudades |
| `ciudad/create/` | ninguno | GET/POST | Crear ciudad |
| `ciudad/<int:pk>/edit/` | pk (id) | GET/POST | Editar ciudad |
| `ciudad/<int:pk>/delete/` | pk (id) | GET/POST | Eliminar ciudad |

### Cómo funcionan los parámetros

```
URL: /pais/5/edit/

<int:pk> → Captura el número 5
           pk = primary key (clave primaria)
           
Django automáticamente:
  1. Obtiene el objeto: Pais.objects.get(pk=5)
  2. Pasa a la vista: self.object = pais_con_id_5
  3. Renderiza con datos: formulario pre-lleno
```

### Archivo: `config/urls.py` (URLs maestras)

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),      # Panel admin Django
    path('', include('crud.urls')),       # Incluye URLs de crud/urls.py
]
```

**Flujo de enrutamiento**:
```
Solicitud a /pais/
    ↓
config/urls.py busca coincidencias
    ↓
Encuentra: path('', include('crud.urls'))
    ↓
crud/urls.py busca coincidencias
    ↓
Encuentra: path('pais/', PaisListView.as_view())
    ↓
Ejecuta la vista
```

---

## Plantillas (Templates)

### Estructura de plantillas

```
templates/
└── crud/
    ├── base.html                    ← Template base (heredada por otras)
    ├── pais_list.html               ← Hereda de base.html
    ├── pais_form.html               ← Hereda de base.html
    ├── pais_confirm_delete.html     ← Hereda de base.html
    ├── ciudad_list.html             ← Hereda de base.html
    ├── ciudad_form.html             ← Hereda de base.html
    └── ciudad_confirm_delete.html   ← Hereda de base.html
```

### Archivo: `templates/crud/base.html`

Template base que contiene:
- Estructura HTML común
- Estilos CSS (gradientes, colores)
- Navegación principal
- Barra de herramientas

**Características**:
- Uso de `{% block %}` para que otras plantillas hereden
- Estilos profesionales con gradientes
- Diseño responsive
- Componentes reutilizables (botones, tablas, etc.)

### Archivo: `templates/crud/pais_list.html`

```html
{% extends 'crud/base.html' %}

{% block page_title %}Listado de Países{% endblock %}

{% block content %}
<div style="display: flex; justify-content: space-between;">
    <h2>Países</h2>
    <a href="{% url 'pais_create' %}" class="btn btn-primary">+ Nuevo País</a>
</div>

{% if paises %}
    <table>
        <thead>
            <tr>
                <th>ID</th>
                <th>Código</th>
                <th>Descripción</th>
                <th>Estado</th>
                <th>Acciones</th>
            </tr>
        </thead>
        <tbody>
            {% for pais in paises %}
                <tr>
                    <td>{{ pais.id }}</td>
                    <td>{{ pais.codigo }}</td>
                    <td>{{ pais.descripcion }}</td>
                    <td>
                        {% if pais.isActive %}
                            <span class="badge badge-active">Activo</span>
                        {% else %}
                            <span class="badge badge-inactive">Inactivo</span>
                        {% endif %}
                    </td>
                    <td>
                        <a href="{% url 'pais_edit' pais.id %}">Editar</a>
                        <a href="{% url 'pais_delete' pais.id %}">Eliminar</a>
                    </td>
                </tr>
            {% endfor %}
        </tbody>
    </table>
{% else %}
    <p>No hay países registrados.</p>
{% endif %}
{% endblock %}
```

**Conceptos**:
- `{% extends %}` → Hereda de base.html
- `{% block %}` → Define sección personalizada
- `{% for %}` → Itera sobre lista
- `{% if %}` → Condicional
- `{{ variable }}` → Imprime variable
- `{% url 'nombre' parametro %}` → Genera URL

### Archivo: `templates/crud/pais_form.html`

```html
{% extends 'crud/base.html' %}

{% block page_title %}
    {% if form.instance.id %}Editar País{% else %}Crear País{% endif %}
{% endblock %}

{% block content %}
<h2>{% if form.instance.id %}Editar País{% else %}Crear País{% endif %}</h2>

<form method="post">
    {% csrf_token %}
    
    <div class="form-group">
        <label for="{{ form.codigo.id_for_label }}">Código:</label>
        {{ form.codigo }}
    </div>

    <div class="form-group">
        <label for="{{ form.descripcion.id_for_label }}">Descripción:</label>
        {{ form.descripcion }}
    </div>

    <div class="form-group">
        <label for="{{ form.isActive.id_for_label }}">
            {{ form.isActive }}
            Activo
        </label>
    </div>

    <button type="submit" class="btn btn-primary">Guardar</button>
    <a href="{% url 'pais_list' %}" class="btn">Cancelar</a>
</form>
{% endblock %}
```

**Conceptos**:
- `{% csrf_token %}` → Protección contra ataques CSRF
- `{{ form }}` → Renderiza formulario automáticamente
- `form.campo` → Accede a campo específico
- `form.campo.errors` → Muestra errores de validación

---

## Configuración de Django

### Archivo: `config/settings.py`

#### 1. Configuración Básica

```python
SECRET_KEY = 'django-insecure-test-key-do-not-use-in-production'
DEBUG = True                    # En producción: False
ALLOWED_HOSTS = ['*']          # En producción: específicos
```

#### 2. Aplicaciones Instaladas

```python
INSTALLED_APPS = [
    'django.contrib.admin',         # Admin panel
    'django.contrib.auth',          # Autenticación
    'django.contrib.contenttypes',  # Tipos de contenido
    'django.contrib.sessions',      # Sesiones de usuario
    'django.contrib.messages',      # Mensajes flash
    'django.contrib.staticfiles',   # Archivos estáticos
    'crud',                         # Nuestra aplicación
]
```

#### 3. Middleware

```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]
```

Middleware = Funciones que procesan request/response.

#### 4. Base de Datos

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'dbtest',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

#### 5. Plantillas

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Carpeta templates/
        'APP_DIRS': True,                   # Busca en app/templates/
    }
]
```

#### 6. Internacionalización

```python
LANGUAGE_CODE = 'es-ar'        # Español (Argentina)
TIME_ZONE = 'America/La_Paz'   # Zona horaria
USE_I18N = True                # Internacionalización
USE_TZ = True                  # Zona horaria
```

#### 7. Archivos Estáticos

```python
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
```

---

## Librerías y Dependencias

### Archivo: `requirements.txt`

```
Django==5.0.1
psycopg[binary]==3.3.2
```

### Explicación de cada librería

#### Django==5.0.1

**Descripción**: Framework web Python para aplicaciones web rápidas y limpias.

**Propósito en nuestro proyecto**:
- MVT (Model-View-Template) architecture
- ORM (Object-Relational Mapping) para BD
- Admin panel automático
- Sistema de autenticación
- Protección CSRF
- Validación de formularios

**Características usadas**:
```python
# Modelos
from django.db import models

# Vistas genéricas
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

# URLs
from django.urls import path, include

# Admin
from django.contrib import admin

# Formularios automáticos
from django import forms
```

#### psycopg[binary]==3.3.2

**Descripción**: Adaptador PostgreSQL para Python con soporte binario.

**Propósito**: Permite que Django se comunique con PostgreSQL.

**Por qué usamos [binary]**: Incluye bibliotecas compiladas para máxima compatibilidad con Python 3.13.

**Alternativa antigua**: `psycopg2-binary` (incompatible con Python 3.13.9).

---

## Instalación Paso a Paso

### 1. Crear ambiente virtual (opcional pero recomendado)

```bash
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

**Que hace**:
- Descarga Django 5.0.1
- Descarga psycopg 3.3.2
- Las instala en el ambiente

### 3. Verificar instalación

```bash
python -m django --version
# Salida: 5.0.1
```

### 4. Verificar conexión a BD

```bash
python manage.py dbshell
# Si abre consola SQL, conexión OK
```

---

## Migración de Base de Datos

### ¿Qué es una migración?

Migración = Archivo que describe cambios en la estructura de la BD.

```
0001_initial.py
    ↓
CREATE TABLE pais (...)
CREATE TABLE ciudad (...)
```

### Archivo: `crud/migrations/0001_initial.py`

```python
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        # Crear tabla PAIS
        migrations.CreateModel(
            name='Pais',
            fields=[
                ('id', models.AutoField(...)),
                ('codigo', models.CharField(...)),
                ('descripcion', models.CharField(...)),
                ('isActive', models.BooleanField(...)),
            ],
        ),
        
        # Crear tabla CIUDAD con FK a PAIS
        migrations.CreateModel(
            name='Ciudad',
            fields=[
                ('id', models.AutoField(...)),
                ('codigo', models.CharField(...)),
                ('descripcion', models.CharField(...)),
                ('isActive', models.BooleanField(...)),
                ('idPais', models.ForeignKey(...)),
            ],
        ),
    ]
```

### Pasos de migración

#### Paso 1: Crear migración

```bash
python manage.py makemigrations crud
```

**Que hace**:
- Analiza models.py
- Compara con migración anterior
- Crea archivo 0001_initial.py
- Escribe SQL necesario

**Salida**:
```
Migrations for 'crud':
  crud/migrations/0001_initial.py
    - Create model Pais
    - Create model Ciudad
```

#### Paso 2: Aplicar migración

```bash
python manage.py migrate
```

**Que hace**:
- Lee las migraciones
- Ejecuta SQL en PostgreSQL
- Crea tablas en la BD
- Registra qué migraciones se aplicaron

**Salida**:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, crud, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  ...
  Applying crud.0001_initial... OK
  Applying sessions.0001_initial... OK
```

### Verificar en PostgreSQL

```bash
# Abrir consola PostgreSQL
psql -h localhost -U postgres -d dbtest

# Listar tablas
\dt

# Ver estructura de tabla pais
\d pais

# Ver estructura de tabla ciudad
\d ciudad
```

---

## Ejecución de la Aplicación

### 1. Crear superusuario (Admin)

```bash
python manage.py createsuperuser
```

**Interactivo**:
```
Username: admin
Email: admin@example.com
Password: admin123
Password (again): admin123
```

O sin interacción:

```bash
python manage.py createsuperuser --noinput --username admin --email admin@example.com
```

### 2. Iniciar servidor

```bash
python manage.py runserver 0.0.0.0:8001
```

**Salida**:
```
Watching for file changes with StatReloader
Performing system checks...
System check identified 0 issues (0 silenced).
January 13, 2026 - 11:22:51
Django version 5.0.1, using settings 'config.settings'
Starting development server at http://0.0.0.0:8001/
Quit the server with CONTROL-C.
```

### 3. Acceder a la aplicación

```
Frontend: http://localhost:8001/
Admin:    http://localhost:8001/admin/

Usuario: admin
Contraseña: admin123
```

### 4. URLs disponibles

```
http://localhost:8001/pais/              → Lista de países
http://localhost:8001/pais/create/       → Crear país
http://localhost:8001/pais/1/edit/       → Editar país con ID 1
http://localhost:8001/pais/1/delete/     → Eliminar país con ID 1

http://localhost:8001/ciudad/            → Lista de ciudades
http://localhost:8001/ciudad/create/     → Crear ciudad
http://localhost:8001/ciudad/1/edit/     → Editar ciudad con ID 1
http://localhost:8001/ciudad/1/delete/   → Eliminar ciudad con ID 1

http://localhost:8001/admin/             → Panel administrativo
```

---

## Flujo Completo de una Solicitud

### Ejemplo: Crear un nuevo país

```
1. USUARIO
   └─ Click en "Nuevo País" → GET /pais/create/

2. URLS (config/urls.py)
   └─ include('crud.urls')

3. URLS (crud/urls.py)
   └─ path('pais/create/', PaisCreateView.as_view(), name='pais_create')

4. VIEW (PaisCreateView)
   └─ GET: Renderiza formulario vacío

5. TEMPLATE (pais_form.html)
   └─ Muestra formulario HTML con campos

6. USUARIO
   └─ Completa: código="BO", descripción="Bolivia", isActive=True
   └─ Click en "Guardar" → POST /pais/create/

7. VIEW (PaisCreateView)
   └─ Valida datos
   └─ Ejecuta: Pais.objects.create(codigo="BO", ...)

8. MODEL (Pais)
   └─ INSERT INTO pais (codigo, descripcion, isActive) 
      VALUES ('BO', 'Bolivia', true)

9. DATABASE (PostgreSQL)
   └─ Crea registro con ID=1

10. VIEW
    └─ Redirige a success_url = /pais/

11. USUARIO
    └─ Ve lista actualizada con el nuevo país
```

---

## Comandos Útiles

### Desarrollo

```bash
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Shell interactivo de Django
python manage.py shell

# Limpiar BD y empezar de cero
python manage.py flush

# Crear datos de prueba
python manage.py shell < seed.py
```

### Producción

```bash
# Recolectar archivos estáticos
python manage.py collectstatic

# Ejecutar servidor con gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000

# Tests
python manage.py test
```

---

## Ventajas de esta Arquitectura

✅ **Modular**: Fácil de extender y mantener  
✅ **DRY** (Don't Repeat Yourself): Código reutilizable  
✅ **Seguridad**: CSRF protection, SQL injection prevention  
✅ **Escalable**: Preparado para crecer  
✅ **Admin integrado**: Gestión de datos sin código extra  
✅ **ORM**: No escribir SQL crudo  
✅ **Validación**: Automática en modelos y formularios  

---

## Conclusión

Este proyecto demuestra cómo:
- ✅ Estructura un proyecto Django profesional
- ✅ Crear relaciones entre modelos
- ✅ Implementar CRUD completo
- ✅ Usar class-based views
- ✅ Crear plantillas HTML reutilizables
- ✅ Conectar a PostgreSQL
- ✅ Proteger aplicación web

**Para ampliar el proyecto, podrías agregar:**
- Autenticación y permisos
- APIs REST
- Búsqueda y filtros
- Paginación
- Pruebas unitarias
- Despliegue en producción

---

**Fecha**: Enero 2026  
**Versión Django**: 5.0.1  
**Python**: 3.13.9  
**Base de Datos**: PostgreSQL
