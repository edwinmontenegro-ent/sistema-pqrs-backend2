import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-clave-default-desarrollo')
DEBUG = True
ALLOWED_HOSTS = ['*']

# --- APLICACIONES INSTALADAS ---
INSTALLED_APPS = [
    'jazzmin',                  # <--- EL DISEÑO (Siempre primero)
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Librerias de terceros
    'rest_framework',
    'corsheaders',
    # Mis Apps
    'apps.pqrs_core',
]

# --- MIDDLEWARE ---
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# --- BASE DE DATOS ---
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'db_pqrs',
        'USER': 'user_pqrs',
        'PASSWORD': 'user_password_segura',
        'HOST': 'db',
        'PORT': '3306',
    }
}

# --- VALIDACION DE PASSWORD ---
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# --- IDIOMA Y ZONA HORARIA ---
LANGUAGE_CODE = 'es-co'
TIME_ZONE = 'America/Bogota'
USE_I18N = True
USE_TZ = True

# --- ARCHIVOS ESTATICOS (CSS/JS) ---
STATIC_URL = 'static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- API REST ---
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.AllowAny']
}
CORS_ALLOW_ALL_ORIGINS = True

# --- LOGIN Y REDIRECCIONES ---
LOGIN_URL = '/api/v1/ingresar/'
LOGIN_REDIRECT_URL = '/api/v1/radicar/'
LOGOUT_REDIRECT_URL = '/api/v1/ingresar/'

# --- CONFIGURACION JAZZMIN (TEMA DARK & PINK) ---
JAZZMIN_SETTINGS = {
    "site_title": "QU-B Admin",
    "site_header": "QU-B PQRS",
    "site_brand": "QU-B Admin",
    "welcome_sign": "Bienvenido al Panel QU-B",
    "copyright": "QU-B Systems",
    "search_model": ["pqrs_core.PQRS"],
    "show_ui_builder": False,
    "custom_css": "css/admin_cherry.css",
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.Group": "fas fa-users",
        "pqrs_core.PQRS": "fas fa-envelope-open-text",
        "pqrs_core.TipoPQRS": "fas fa-tags",
        "pqrs_core.EstadoPQRS": "fas fa-tasks",
    },
}
JAZZMIN_UI_TWEAKS = {
    "theme": "darkly",
    "dark_mode_theme": "darkly",
}

# --- CORRECCION DE SEGURIDAD (PARA QUE NO BLOQUEE ROLES) ---
CSRF_TRUSTED_ORIGINS = ['http://localhost:8000', 'http://127.0.0.1:8000']
SESSION_ENGINE = "django.contrib.sessions.backends.db"
# Relajamos seguridad solo para desarrollo local
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False
