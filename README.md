# CRUD Django - Gestión de Países y Ciudades

Sistema CRUD simple implementado en Django para gestionar Países y Ciudades con relación uno-a-muchos (1:N).

## 📋 Características

- **Tabla PAIS**
  - ID (auto_increment)
  - Código (varchar 45)
  - Descripción (varchar 25)
  - Estado activo/inactivo (tinyint)

- **Tabla CIUDAD**
  - ID (auto_increment)
  - ID País (FK - clave foránea)
  - Código (varchar 10)
  - Descripción (varchar 150)
  - Estado activo/inactivo (tinyint)

- **Relación**: 1 País → N Ciudades

## 🚀 Requisitos

- Python 3.13.9
- Django 5.0.1
- PostgreSQL (en Docker)
- psycopg 3.3.2 (driver PostgreSQL)

## 📦 Instalación

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Configurar base de datos PostgreSQL

Asegúrese que PostgreSQL esté corriendo en Docker:
```bash
# Host: localhost
# Puerto: 5432
# Usuario: postgres
# Contraseña: password
# Base de datos: dbtest
```

### 3. Ejecutar migraciones

```bash
python manage.py migrate
```

### 4. Crear superusuario (admin)

```bash
python manage.py createsuperuser
```

## 🏃 Ejecutar la aplicación

```bash
python manage.py runserver 127.0.0.1:5000
```

La aplicación estará disponible en: **http://127.0.0.1:5000/**

## 🌐 URLs Disponibles

### 🎨 Interfaz Swagger/OpenAPI (RECOMENDADO)
- `GET /api/docs/` - **Swagger UI** - Interfaz interactiva para probar API
- `GET /api/redoc/` - **ReDoc** - Documentación alternativa
- `GET /api/schema/` - **OpenAPI Schema** - Esquema JSON

### 🌐 Interfaz Web HTML
**Países**
- `GET /pais/` - Listar todos los países
- `GET /pais/create/` - Formulario para crear país
- `POST /pais/create/` - Guardar nuevo país
- `GET /pais/<id>/edit/` - Formulario para editar país
- `POST /pais/<id>/edit/` - Guardar cambios del país
- `GET /pais/<id>/delete/` - Confirmación de eliminación
- `POST /pais/<id>/delete/` - Eliminar país

**Ciudades**
- `GET /ciudad/` - Listar todas las ciudades
- `GET /ciudad/create/` - Formulario para crear ciudad
- `POST /ciudad/create/` - Guardar nueva ciudad
- `GET /ciudad/<id>/edit/` - Formulario para editar ciudad
- `POST /ciudad/<id>/edit/` - Guardar cambios de ciudad
- `GET /ciudad/<id>/delete/` - Confirmación de eliminación
- `POST /ciudad/<id>/delete/` - Eliminar ciudad

### 🔌 API REST (JSON)
**Países**
- `GET /api/paises/` - Listar todos
- `POST /api/paises/` - Crear nuevo
- `GET /api/paises/{id}/` - Obtener uno
- `PUT /api/paises/{id}/` - Actualizar (completo)
- `PATCH /api/paises/{id}/` - Actualizar (parcial)
- `DELETE /api/paises/{id}/` - Eliminar

**Ciudades**
- `GET /api/ciudades/` - Listar todos
- `POST /api/ciudades/` - Crear nuevo
- `GET /api/ciudades/{id}/` - Obtener uno
- `PUT /api/ciudades/{id}/` - Actualizar (completo)
- `PATCH /api/ciudades/{id}/` - Actualizar (parcial)
- `DELETE /api/ciudades/{id}/` - Eliminar

### ⚙️ Administración
- `GET /admin/` - Panel administrativo de Django

**Credenciales por defecto:**
- Usuario: `admin`
- Contraseña: `admin123`

## 📁 Estructura del Proyecto

```
prueba-django/
├── manage.py                 # Script de gestión de Django
├── requirements.txt          # Dependencias del proyecto
├── README.md                 # Este archivo
│
├── config/                   # Configuración del proyecto
│   ├── __init__.py
│   ├── settings.py          # Configuraciones de Django
│   ├── urls.py              # Rutas principales
│   ├── asgi.py
│   └── wsgi.py
│
├── crud/                     # Aplicación principal
│   ├── __init__.py
│   ├── admin.py             # Configuración de admin
│   ├── apps.py              # Configuración de la app
│   ├── models.py            # Modelos (Pais y Ciudad)
│   ├── views.py             # Vistas CRUD
│   ├── urls.py              # Rutas de la app
│   └── migrations/          # Migraciones de BD
│       ├── 0001_initial.py  # Creación inicial de tablas
│
├── templates/               # Plantillas HTML
│   └── crud/
│       ├── base.html                # Template base
│       ├── pais_list.html           # Listado de países
│       ├── pais_form.html           # Formulario de país
│       ├── pais_confirm_delete.html # Confirmación eliminar país
│       ├── ciudad_list.html         # Listado de ciudades
│       ├── ciudad_form.html         # Formulario de ciudad
│       └── ciudad_confirm_delete.html # Confirmación eliminar ciudad
│
└── static/                  # Archivos estáticos (CSS, JS, imágenes)
```

## 🛠️ Tecnologías Utilizadas

- **Framework**: Django 5.0.1
- **Base de Datos**: PostgreSQL
- **Driver BD**: psycopg 3.3.2
- **Lenguaje**: Python 3.13.9
- **Frontend**: HTML5, CSS3 (vanilla)

## ⚙️ Configuración Django

### Settings principales (config/settings.py)

```python
# Base de datos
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

# Idioma y zona horaria
LANGUAGE_CODE = 'es-ar'
TIME_ZONE = 'America/La_Paz'

# Aplicaciones instaladas
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'crud',
]
```

## 📝 Ejemplos de Uso

### Crear un país

1. Navegar a `/pais/create/`
2. Completar formulario:
   - Código: `BO`
   - Descripción: `Bolivia`
   - Activo: ✓
3. Hacer clic en "Guardar"

### Crear una ciudad

1. Navegar a `/ciudad/create/`
2. Seleccionar país (ej: Bolivia)
3. Completar datos:
   - Código: `LP`
   - Descripción: `La Paz`
   - Activo: ✓
4. Hacer clic en "Guardar"

## 🔒 Seguridad

⚠️ **Importante**: Esta es una aplicación de demostración. Para producción:

- Cambiar `SECRET_KEY` en settings.py
- Cambiar `DEBUG = False`
- Usar variables de entorno para credenciales sensibles
- Implementar HTTPS
- Configurar ALLOWED_HOSTS correctamente
- Usar una contraseña fuerte para el superusuario

## 📖 Comandos Útiles

```bash
# Crear migraciones
python manage.py makemigrations crud

# Aplicar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Ejecutar shell de Django
python manage.py shell

# Recolectar archivos estáticos
python manage.py collectstatic

# Ejecutar tests
python manage.py test
```

## 📞 Soporte

Para más información sobre Django, visite: [https://www.djangoproject.com/](https://www.djangoproject.com/)

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo licencia MIT.

---

**Creado**: 13 de enero de 2026
**Versión Django**: 5.0.1
**Python**: 3.13.9
