"""
WSGI config for eglise_finances project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eglise_finances.settings')

application = get_wsgi_application()
