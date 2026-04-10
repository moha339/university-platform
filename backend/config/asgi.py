"""
ASGI config for university admissions platform
Handles WebSocket connections for Phase 2 (live chat, notifications)
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')
application = get_asgi_application()
