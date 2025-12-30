# 🔧 API REST (Optionnel)

Si vous souhaiter ajouter une API REST pour intégrer d'autres systèmes:

## Installation

```bash
pip install djangorestframework django-cors-headers
```

## Configuration (settings.py)

```python
INSTALLED_APPS = [
    # ...
    'rest_framework',
    'corsheaders',
    'gestion',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    # ...
]

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ]
}
```

## Fichier serializers.py

```python
from rest_framework import serializers
from gestion.models import Membre, Cotisation, Don, Emprunt

class MembreSerializer(serializers.ModelSerializer):
    total_cotise = serializers.SerializerMethodField()
    pourcentage = serializers.SerializerMethodField()
    
    class Meta:
        model = Membre
        fields = ['id', 'numero_membre', 'total_cotise', 'pourcentage', 'categorie']
    
    def get_total_cotise(self, obj):
        return obj.get_total_cotise()
    
    def get_pourcentage(self, obj):
        return obj.get_pourcentage_progression()

class CotisationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cotisation
        fields = ['id', 'membre', 'montant', 'date_paiement', 'statut']
```

## Fichier api_views.py

```python
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from gestion.models import Membre, Cotisation
from serializers import MembreSerializer, CotisationSerializer

class MembreViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Membre.objects.all()
    serializer_class = MembreSerializer
    permission_classes = [IsAuthenticated]

class CotisationViewSet(viewsets.ModelViewSet):
    queryset = Cotisation.objects.all()
    serializer_class = CotisationSerializer
    permission_classes = [IsAuthenticated]
```

## Configuration des URLs (urls.py)

```python
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from gestion.api_views import MembreViewSet, CotisationViewSet

router = DefaultRouter()
router.register('membres', MembreViewSet)
router.register('cotisations', CotisationViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
```

## Utilisation

```bash
# Récupérer tous les membres
GET http://localhost:8000/api/membres/

# Récupérer un membre spécifique
GET http://localhost:8000/api/membres/1/

# Lister les cotisations
GET http://localhost:8000/api/cotisations/

# Créer une cotisation
POST http://localhost:8000/api/cotisations/
{
    "membre": 1,
    "montant": 100000,
    "date_paiement": "2025-12-30"
}
```

---

**Cette API est optionnelle et peut être implémentée ultérieurement.**
