# 🗂️ INDEX DES FICHIERS - Gestion Financière d'Église

## 📍 Localisation du projet
```
C:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances\
```

## 📂 Structure complète

### Configuration Django
```
eglise_finances/
├── manage.py                          ← Point d'entrée principal
├── eglise_finances/
│   ├── settings.py                    ← Configuration (DEBUG, BD, INSTALLED_APPS)
│   ├── urls.py                        ← Routes principales
│   ├── asgi.py                        ← Configuration ASGI
│   └── wsgi.py                        ← Configuration WSGI
```

### Application principale
```
gestion/
├── models.py                          ← 6 modèles (Categorie, Membre, Cotisation, Don, Emprunt, Remboursement)
├── views.py                           ← Vues (authentification, dashboards, gestion)
├── urls.py                            ← Routes application
├── forms.py                           ← Formulaires Django
├── admin.py                           ← Interface admin Django
├── apps.py                            ← Configuration app
└── tests.py                           ← Tests (à compléter)
```

### Templates HTML
```
templates/gestion/
├── base.html                          ← Template de base (navbar, sidebar, CSS)
├── login.html                         ← Page de connexion
├── pdf_template.html                  ← Template PDF récapitulatif
├── admin/
│   ├── dashboard.html                 ← Dashboard administrateur
│   ├── liste_membres.html             ← Liste des membres
│   ├── detail_membre.html             ← Détail d'un membre
│   ├── form_cotisation.html           ← Formulaire cotisation
│   ├── form_don.html                  ← Formulaire don
│   ├── form_emprunt.html              ← Formulaire emprunt
│   └── form_remboursement.html        ← Formulaire remboursement
└── member/
    └── dashboard.html                 ← Dashboard personnel membre
```

### Fichiers statiques
```
static/
├── css/                               ← Fichiers CSS personnalisés
├── js/                                ← Fichiers JavaScript personnalisés
└── images/                            ← Images et logos
```

### Migrations BD
```
migrations/
├── __init__.py
├── 0001_initial.py                    ← Première migration (générer avec makemigrations)
└── 0002_...py                         ← Migrations suivantes
```

### Commandes Django personnalisées
```
management/commands/
├── __init__.py
└── init_db.py                         ← Initialisation BD + données de test
```

### Filtres personnalisés
```
templatetags/
├── __init__.py
└── custom_filters.py                  ← Filtres Django (is_admin, is_member, format_currency)
```

### Documentation
```
├── README.md                          ← Documentation complète du projet
├── USAGE_GUIDE.md                     ← Guide d'utilisation (Admin + Membre)
├── DEPLOYMENT.md                      ← Guide de déploiement en production
├── PROJECT_SUMMARY.md                 ← Résumé complet du projet
├── requirements.txt                   ← Dépendances Python
└── .gitignore                         ← Configuration Git
```

### Scripts de démarrage
```
├── start.bat                          ← Script de démarrage Windows
└── start.sh                           ← Script de démarrage Linux/Mac
```

---

## 🔍 Guide pour trouver les fonctionnalités

### 🔐 Authentification
**Fichier**: [gestion/views.py](gestion/views.py#L1-L50)
- Fonction `login_view()` - Page de connexion
- Fonction `logout_view()` - Déconnexion
- Fonctions `is_admin()` et `is_member()` - Vérification de rôles

### 📊 Dashboard Admin
**Fichier**: [gestion/views.py](gestion/views.py#L70-L160)
- Fonction `admin_dashboard()` - Statistiques globales et graphiques
**Template**: [templates/gestion/admin/dashboard.html](templates/gestion/admin/dashboard.html)

### 👤 Dashboard Membre
**Fichier**: [gestion/views.py](gestion/views.py#L165-L220)
- Fonction `member_dashboard()` - Vue personnelle du membre
**Template**: [templates/gestion/member/dashboard.html](templates/gestion/member/dashboard.html)

### 👥 Gestion des Membres
**Fichier**: [gestion/views.py](gestion/views.py#L225-L310)
- Fonction `liste_membres()` - Liste avec filtrage
- Fonction `detail_membre()` - Détail complet
**Templates**:
- [templates/gestion/admin/liste_membres.html](templates/gestion/admin/liste_membres.html)
- [templates/gestion/admin/detail_membre.html](templates/gestion/admin/detail_membre.html)

### 💰 Opérations Financières
**Fichier**: [gestion/views.py](gestion/views.py#L310-L450)
- `creer_cotisation()` - Ajouter cotisation
- `valider_cotisation()` - Valider cotisation
- `creer_don()` - Enregistrer don
- `creer_emprunt()` - Enregistrer emprunt
- `creer_remboursement()` - Enregistrer remboursement

### 📄 Génération PDF
**Fichier**: [gestion/views.py](gestion/views.py#L450-L490)
- Fonction `generer_pdf()` - Génération PDF WeasyPrint
**Template**: [templates/gestion/pdf_template.html](templates/gestion/pdf_template.html)

### 📤 Export Excel
**Fichier**: [gestion/views.py](gestion/views.py#L490-L530)
- Fonction `export_excel()` - Export openpyxl

### 🗄️ Modèles de données
**Fichier**: [gestion/models.py](gestion/models.py)
- `Categorie` - Catégories de membres
- `Membre` - Profils des membres
- `Cotisation` - Paiements de cotisation
- `Don` - Donations
- `Emprunt` - Emprunts accordés
- `Remboursement` - Paiements d'emprunts

### 📋 Formulaires
**Fichier**: [gestion/forms.py](gestion/forms.py)
- `LoginForm` - Connexion
- `MembreForm` - Gestion membre
- `CotisationForm` - Cotisation
- `DonForm` - Don
- `EmpruntForm` - Emprunt
- `RemboursementForm` - Remboursement

### 🔗 Routes (URLs)
**Fichier**: [gestion/urls.py](gestion/urls.py)
Liste complète de toutes les routes disponibles

### ⚙️ Configuration
**Fichier**: [eglise_finances/settings.py](eglise_finances/settings.py)
- `INSTALLED_APPS` - Applications enregistrées
- `DATABASES` - Configuration base de données
- `SHARED_ADMIN_PASSWORD` - Mot de passe admin par défaut
- `SHARED_MEMBER_PASSWORD` - Mot de passe membre par défaut

### 🔧 Interface Admin Django
**Fichier**: [gestion/admin.py](gestion/admin.py)
- Enregistrement des modèles pour admin Django
- Actions personnalisées

### 🚀 Initialisation BD
**Fichier**: [gestion/management/commands/init_db.py](gestion/management/commands/init_db.py)
- Crée groupes (Administrateurs, Membres)
- Crée 4 catégories
- Crée utilisateurs de test

### 📖 Documentation
- [README.md](README.md) - Vue d'ensemble et installation
- [USAGE_GUIDE.md](USAGE_GUIDE.md) - Guide complet d'utilisation
- [DEPLOYMENT.md](DEPLOYMENT.md) - Déploiement en production
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Résumé du projet

---

## ⚙️ Configuration rapide

### Installation
```bash
cd C:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Démarrage
```bash
# Option 1: Script automatique
start.bat

# Option 2: Manuel
python manage.py migrate
python manage.py init_db
python manage.py runserver
```

### Accès
- **URL**: http://localhost:8000
- **Admin**: admin_eglise / admin_eglise_2025
- **Membre**: membre_eglise / membre_eglise_2025

---

## 📝 Commandes utiles

```bash
# Créer les tables
python manage.py migrate

# Créer une migration
python manage.py makemigrations

# Initialiser les données
python manage.py init_db

# Lancer le serveur
python manage.py runserver

# Accéder à l'admin Django
python manage.py runserver  # puis http://localhost:8000/admin

# Créer un utilisateur
python manage.py createsuperuser

# Vider les sessions expirées
python manage.py clearsessions

# Sauvegarder les données
python manage.py dumpdata > backup.json

# Restaurer les données
python manage.py loaddata backup.json
```

---

## 🎯 Points d'entrée principaux

| Rôle | URL | Identifiants |
|------|-----|--------------|
| Administrateur | http://localhost:8000 | admin_eglise / admin_eglise_2025 |
| Membre | http://localhost:8000 | membre_eglise / membre_eglise_2025 |
| Admin Django | http://localhost:8000/admin | admin_eglise / admin_eglise_2025 |

---

## 📚 Ressources

- **Django Documentation**: https://docs.djangoproject.com
- **Bootstrap 5**: https://getbootstrap.com
- **Chart.js**: https://www.chartjs.org
- **WeasyPrint**: https://weasyprint.org
- **openpyxl**: https://openpyxl.readthedocs.io

---

**Dernière mise à jour**: Décembre 2025
**Tous les fichiers sont prêts à l'emploi ✅**
