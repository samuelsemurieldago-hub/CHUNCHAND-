import os
import django
from django.core.management import call_command
os.environ.setdefault('DJANGO_SETTINGS_MODULE','eglise_finances.settings')
django.setup()
call_command('showmigrations','gestion')