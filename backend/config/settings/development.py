"""
Development settings for university admissions platform
Extends base.py with development-specific configurations
"""

from .base import *

# Enable debug mode in development
DEBUG = True
ALLOWED_HOSTS = ['*']

# Use SQLite for easier local development (optional - uses PostgreSQL by default)
# Uncomment below to use SQLite instead
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }

# Development email backend (prints to console)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Disable CSRF for easier testing (use with caution)
# CSRF_COOKIE_SECURE = False
# SESSION_COOKIE_SECURE = False

# Allow all CORS origins in development
CORS_ALLOWED_ORIGINS = ['http://localhost:3000', 'http://127.0.0.1:3000', 'http://localhost:8000']

# Enhanced logging in development
LOGGING['handlers']['console']['formatter'] = 'verbose'

# Disable security checks in development
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# Django Debug Toolbar (optional)
try:
    import debug_toolbar
    INSTALLED_APPS += ['debug_toolbar']
    MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
    INTERNAL_IPS = ['127.0.0.1']
except ImportError:
    pass
