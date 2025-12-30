import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE','eglise_finances.settings')
django.setup()
from gestion.models import Membre, Categorie, Cotisation, Don
print('Membres:', Membre.objects.count())
print('Categories:', Categorie.objects.count())
print('Cotisations:', Cotisation.objects.count())
print('Dons:', Don.objects.count())