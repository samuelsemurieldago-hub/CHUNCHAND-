"""
ASGI config for eglise_finances project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eglise_finances.settings')

application = get_asgi_application()
