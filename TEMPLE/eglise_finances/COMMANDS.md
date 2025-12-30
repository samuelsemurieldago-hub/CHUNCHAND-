# ⚡ COMMANDES ESSENTIELLES - Gestion Financière d'Église

## 🚀 Démarrage rapide (Windows)

### Première utilisation
```bash
# 1. Ouvrir PowerShell dans le dossier du projet
cd C:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances

# 2. Créer l'environnement virtuel
python -m venv venv

# 3. Activer l'environnement
venv\Scripts\activate

# 4. Installer les dépendances
pip install -r requirements.txt

# 5. Créer la base de données
python manage.py migrate

# 6. Initialiser les données
python manage.py init_db

# 7. Lancer le serveur
python manage.py runserver
```

Puis ouvrez: **http://localhost:8000**

---

## 🚀 Démarrage rapide (Linux/Mac)

```bash
# 1. Naviguer vers le projet
cd ~/TEMPLE/eglise_finances

# 2. Créer l'environnement virtuel
python3 -m venv venv

# 3. Activer l'environnement
source venv/bin/activate

# 4. Installer les dépendances
pip install -r requirements.txt

# 5. Créer la base de données
python manage.py migrate

# 6. Initialiser les données
python manage.py init_db

# 7. Lancer le serveur
python manage.py runserver
```

---

## 📋 Commandes Django courantes

### Gestion de la base de données
```bash
# Créer les migrations (après modification des modèles)
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Afficher l'état des migrations
python manage.py showmigrations

# Revenir à une migration antérieure
python manage.py migrate gestion 0001
```

### Gestion des données
```bash
# Initialiser les données de départ
python manage.py init_db

# Vider les sessions expirées
python manage.py clearsessions

# Sauvegarder toutes les données
python manage.py dumpdata > backup.json

# Restaurer les données depuis une sauvegarde
python manage.py loaddata backup.json

# Sauvegarder uniquement les modèles gestion
python manage.py dumpdata gestion > gestion_backup.json
```

### Utilisateurs et permissions
```bash
# Créer un superutilisateur
python manage.py createsuperuser

# Changer le mot de passe d'un utilisateur
python manage.py changepassword username

# Créer un groupe
python manage.py shell
>>> from django.contrib.auth.models import Group
>>> Group.objects.create(name="Administrateurs")
>>> Group.objects.create(name="Membres")
```

### Shell Django interactif
```bash
# Lancer le shell
python manage.py shell

# Ensuite vous pouvez exécuter:
>>> from gestion.models import Membre, Categorie
>>> Categorie.objects.all()
>>> Membre.objects.all()
>>> membre = Membre.objects.first()
>>> print(membre.get_total_cotise())
>>> print(membre.get_pourcentage_progression())
```

### Serveur de développement
```bash
# Lancer sur port 8000 (défaut)
python manage.py runserver

# Lancer sur un port spécifique
python manage.py runserver 8080

# Lancer accessible de l'extérieur
python manage.py runserver 0.0.0.0:8000

# Lancer en mode debug avec autoreload
python manage.py runserver --reload
```

### Fichiers statiques
```bash
# Collecter les fichiers statiques
python manage.py collectstatic

# Collecter en supprimant les anciens
python manage.py collectstatic --clear

# Vérifier les fichiers statiques
python manage.py findstatic gestion/static/css/style.css
```

---

## 🔍 Commandes utiles en production

```bash
# Générer une nouvelle clé secrète
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'

# Vérifier la configuration
python manage.py check

# Vérifier la configuration pour la production
python manage.py check --deploy

# Compresser les fichiers statiques (si whitenoise installé)
python manage.py compress

# Générer les fichiers de traduction
python manage.py compilemessages
```

---

## 📦 Gestion des dépendances

```bash
# Installer les dépendances
pip install -r requirements.txt

# Mettre à jour les dépendances
pip install -r requirements.txt --upgrade

# Installer une dépendance spécifique
pip install Django==4.2.7

# Installer en mode développement
pip install -e .

# Générer le fichier requirements.txt
pip freeze > requirements.txt

# Vérifier les dépendances obsolètes
pip list --outdated

# Afficher les dépendances du projet
pip show Django
```

---

## 🐛 Dépannage

### Problème: Port 8000 déjà utilisé
```bash
# Tuer le processus (Windows)
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Ou utiliser un autre port
python manage.py runserver 8080
```

### Problème: Migrations non appliquées
```bash
# Vérifier l'état
python manage.py showmigrations

# Appliquer les migrations
python manage.py migrate

# Refaire les migrations
python manage.py migrate --fake-initial
```

### Problème: Erreur d'importation
```bash
# Vérifier l'installation des dépendances
pip install -r requirements.txt

# Vérifier le Python path
python -c "import sys; print(sys.path)"

# Vérifier Django
python -c "import django; print(django.VERSION)"
```

### Problème: PDF ne se génère pas
```bash
# Vérifier WeasyPrint
pip install WeasyPrint

# Sur Windows, vous devrez peut-être installer les dépendances système
# Consultez: https://weasyprint.readthedocs.io/en/stable/install.html
```

---

## 🧪 Tests (optionnel)

```bash
# Lancer tous les tests
python manage.py test

# Lancer les tests d'une app
python manage.py test gestion

# Lancer un test spécifique
python manage.py test gestion.tests.MyTestCase

# Lancer avec verbosité
python manage.py test --verbosity=2

# Voir la couverture de test
coverage run --source='.' manage.py test
coverage report
```

---

## 🔐 Sécurité

### Avant le déploiement
```bash
# Vérifier les paramètres de sécurité
python manage.py check --deploy

# Afficher les avertissements de sécurité
python manage.py check --tag security

# Générer une nouvelle SECRET_KEY
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

### Mots de passe
```bash
# Changer le mot de passe admin
python manage.py changepassword admin_eglise

# Réinitialiser tous les mots de passe
python manage.py shell
>>> from django.contrib.auth.models import User
>>> for u in User.objects.all():
...     u.set_password('newpassword')
...     u.save()
```

---

## 📊 Analyse et monitoring

```bash
# Afficher les statistiques de la BD
python manage.py dbshell

# Vérifier la connexion à la BD
python manage.py dbshell
> .tables
> .schema

# Compter les objets
python manage.py shell
>>> from gestion.models import Membre, Cotisation
>>> Membre.objects.count()
>>> Cotisation.objects.count()
```

---

## 🚀 Déploiement avec Gunicorn

```bash
# Installer Gunicorn
pip install gunicorn

# Démarrer l'application
gunicorn eglise_finances.wsgi:application --bind 0.0.0.0:8000

# Avec workers multiples
gunicorn eglise_finances.wsgi:application --bind 0.0.0.0:8000 --workers 4

# En tant que daemon
gunicorn eglise_finances.wsgi:application --bind 0.0.0.0:8000 --daemon
```

---

## 📝 Logs

```bash
# Afficher les logs en temps réel
python manage.py runserver --verbosity 3

# Sauvegarder les logs dans un fichier
python manage.py runserver > debug.log 2>&1

# Voir les dernières erreurs
tail -f debug.log
```

---

## 🔄 Workflow typique

### Lors d'une modification du modèle
```bash
# 1. Modifier models.py
# 2. Créer une migration
python manage.py makemigrations

# 3. Appliquer la migration
python manage.py migrate

# 4. Tester le changement
python manage.py shell

# 5. Relancer le serveur
python manage.py runserver
```

### Lors du déploiement en production
```bash
# 1. Arrêter le serveur actuel
# 2. Sauvegarder la BD
python manage.py dumpdata > backup.json

# 3. Mettre à jour le code
git pull

# 4. Installer les nouvelles dépendances
pip install -r requirements.txt --upgrade

# 5. Appliquer les migrations
python manage.py migrate

# 6. Collecter les fichiers statiques
python manage.py collectstatic --noinput

# 7. Vérifier la configuration
python manage.py check --deploy

# 8. Redémarrer le serveur
sudo systemctl restart gunicorn
```

---

## 📞 Aide rapide

```bash
# Afficher l'aide générale
python manage.py help

# Afficher l'aide d'une commande
python manage.py help migrate

# Afficher les commandes disponibles
python manage.py help --commands

# Version de Django
python manage.py --version
```

---

**Dernière mise à jour**: Décembre 2025
**Ces commandes couvrent 99% des cas d'usage! 🎯**
