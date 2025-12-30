#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eglise_finances.settings')
django.setup()

from django.core.management import call_command
result = call_command('test', 'gestion.tests_new', verbosity=2)
print("\n" + "="*70)
print("RÉSUMÉ DES TESTS")
print("="*70)
