"""
Production settings for university admissions platform
Stricter security and performance settings for production
"""

from .base import *

# Production security
DEBUG = False
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='yourdomain.com').split(',')

# SSL/Security
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {
    'default-src': ("'self'",),
    'script-src': ("'self'", "'unsafe-inline'"),  # Consider removing unsafe-inline
    'style-src': ("'self'", "'unsafe-inline'"),
}

# HSTS
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# CORS - restrict to frontend domain only
CORS_ALLOWED_ORIGINS = [config('FRONTEND_URL', default='https://yourdomain.com')]

# Cache in production
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': config('REDIS_URL'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            'CONNECTION_POOL_KWARGS': {'max_connections': 50}
        }
    }
}

# Database connection pooling for production
DATABASES['default']['CONN_MAX_AGE'] = 600
DATABASES['default']['ATOMIC_REQUESTS'] = True

# Production logging
import logging.config
log_level = config('LOG_LEVEL', default='INFO')
LOGGING['root']['level'] = log_level
LOGGING['handlers']['file']['filename'] = BASE_DIR / 'logs' / 'production.log'

# Email in production (use django-anymail or SendGrid)
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'

# Static and media files should be served via CDN in production
# Django should not serve these directly
STATIC_URL = '/static/'
MEDIA_URL = '/media/'

# Sentry integration (Phase 2 - optional)
# import sentry_sdk
# from sentry_sdk.integrations.django import DjangoIntegration
#
# sentry_sdk.init(
#     dsn=config('SENTRY_DSN', default=''),
#     integrations=[DjangoIntegration()],
#     traces_sample_rate=0.1,
#     send_default_pii=False
# )
