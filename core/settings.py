# core/settings.py

from pathlib import Path
from decouple import config
import os

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = config('SECRET_KEY', default='django-insecure-change-this')

DEBUG = config('DEBUG', default=True, cast=bool)

ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1').split(',')

INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Third party
    'crispy_forms',
    'crispy_tailwind',
    # Local apps
    'motors',
    'blog',
    'orders',
    'pages',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # For static files
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'motors.context_processors.cart_context',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'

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
TIME_ZONE = 'Europe/Amsterdam'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Media files (product images)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Crispy forms
CRISPY_ALLOWED_TEMPLATE_PACKS = 'tailwind'
CRISPY_TEMPLATE_PACK = 'tailwind'

# Email (for contact form - configure later)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Session for cart
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 86400  # 24 hours



# ============================================
# JAZZMIN ADMIN PANEL CONFIGURATION
# ============================================

JAZZMIN_SETTINGS = {
    # ---- Branding ----
    "site_title": "OutboardMotors Admin",
    "site_header": "OutboardMotors & Engines",
    "site_brand": "OME Admin",
    "site_logo": None,
    "login_logo": None,
    "login_logo_dark": None,
    "site_logo_classes": "img-circle",
    "site_icon": None,
    "welcome_sign": "Welcome to OutboardMotors & Engines Management Panel",
    "copyright": "OutboardMotors and Engines © 2024",

    # ---- Search ----
    "search_model": ["motors.Motor", "orders.Order", "orders.ContactMessage"],
    "user_avatar": None,

    # ---- Top Menu ----
    "topmenu_links": [
        {
            "name": "View Live Site",
            "url": "/",
            "new_window": True,
            "icon": "fas fa-globe",
        },
        {
            "name": "All Motors",
            "url": "/motors/",
            "new_window": True,
            "icon": "fas fa-ship",
        },
        {
            "model": "motors.Motor",
            "icon": "fas fa-plus-circle",
        },
        {
            "name": "New Orders",
            "url": "/admin/orders/order/?status=pending",
            "icon": "fas fa-bell",
        },
    ],

    # ---- User Menu (top right) ----
    "usermenu_links": [
        {
            "name": "View Live Site",
            "url": "/",
            "new_window": True,
            "icon": "fas fa-globe",
        },
        {"model": "auth.user"},
    ],

    # ---- Left Sidebar Navigation ----
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [],

    "order_with_respect_to": [
        "motors",
        "motors.Motor",
        "motors.MotorImage",
        "motors.Brand",
        "orders",
        "orders.Order",
        "orders.OrderItem",
        "orders.ContactMessage",
        "blog",
        "blog.BlogPost",
        "auth",
    ],

    "icons": {
        "auth":                     "fas fa-users-cog",
        "auth.user":                "fas fa-user",
        "auth.Group":               "fas fa-users",
        "motors.Motor":             "fas fa-ship",
        "motors.MotorImage":        "fas fa-images",
        "motors.Brand":             "fas fa-tag",
        "orders.Order":             "fas fa-shopping-cart",
        "orders.OrderItem":         "fas fa-list",
        "orders.ContactMessage":    "fas fa-envelope",
        "blog.BlogPost":            "fas fa-newspaper",
    },

    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",

    # ---- Related Modal ----
    "related_modal_active": True,

    # ---- UI Customizer ----
    "custom_css": None,
    "custom_js": None,
    "use_google_fonts_cdn": True,
    "show_ui_builder": False,

    # ---- Change View ----
    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {
        "auth.user":  "collapsible",
        "auth.group": "vertical_tabs",
    },

    # ---- Language Chooser ----
    "language_chooser": False,
}

JAZZMIN_UI_TWEAKS = {
    # ---- Theme ----
    "navbar_small_text":      False,
    "footer_small_text":      False,
    "body_small_text":        False,
    "brand_small_text":       False,
    "brand_colour":           "navbar-dark",
    "accent":                 "accent-primary",
    "navbar":                 "navbar-dark",
    "no_navbar_border":       False,
    "navbar_fixed":           True,
    "layout_boxed":           False,
    "footer_fixed":           False,
    "sidebar_fixed":          True,
    "sidebar":                "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent":True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style":  False,
    "sidebar_nav_flat_style":    False,

    # ---- Theme colour ----
    "theme":      "default",
    "dark_mode_theme": None,

    # ---- Button classes ----
    "button_classes": {
        "primary":   "btn-primary",
        "secondary": "btn-secondary",
        "info":      "btn-info",
        "warning":   "btn-warning",
        "danger":    "btn-danger",
        "success":   "btn-success",
    },

    # ---- Actions ----
    "actions_sticky_top": True,
}