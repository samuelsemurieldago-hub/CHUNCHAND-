#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eglise_finances.settings')
django.setup()

from django.core.management import call_command
sys.exit(call_command('test', 'gestion', verbosity=2))
