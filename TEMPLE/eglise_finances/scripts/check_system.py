import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE','eglise_finances.settings')
django.setup()
from django.core.checks import run_checks
errors = run_checks()
if not errors:
    print('SYSTEM CHECK: OK - aucune erreur détectée')
else:
    print('SYSTEM CHECK: ERREURS DETECTEES:')
    for e in errors:
        print(e)