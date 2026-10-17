"""
Django settings for teacherapi_scoped project.
PROJECT: teacherapi_scoped
PURPOSE: Demonstrates ScopedRateThrottle in DRF
         — different rate limits for different views/endpoints
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-teacherapi-scoped-secret-key-change-in-production'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',   # Django REST Framework
    'api',              # Our Teacher API app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'teacherapi_scoped.urls'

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

WSGI_APPLICATION = 'teacherapi_scoped.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'

# -----------------------------------------------------------------------
# DRF SCOPED THROTTLE CONFIGURATION
# -----------------------------------------------------------------------
# ScopedRateThrottle lets you assign DIFFERENT rate limits to DIFFERENT views.
# Each view sets a `throttle_scope` property that acts as the key below.
#
# 'view_teacher'   -> applied to TeacherList and TeacherRetrieve views
#                     READ operations: 5 requests per hour per user/IP
#
# 'modify_teacher' -> applied to TeacherCreate, TeacherUpdate, TeacherDestroy
#                     WRITE operations: 2 requests per day per user/IP
#                     (stricter limit to protect data integrity)
#
# This is more flexible than AnonRateThrottle/UserRateThrottle because
# you can control each endpoint group independently.
# -----------------------------------------------------------------------
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_RATES': {
        'view_teacher': '5/hour',      # Scope for read-only views (List, Retrieve)
        'modify_teacher': '2/day',     # Scope for write views (Create, Update, Destroy)
    }
}
