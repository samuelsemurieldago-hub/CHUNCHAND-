#!/bin/bash
# Script pour démarrer l'application Gestion Financière Église

# Activez l'environnement virtuel
echo "Activation de l'environnement virtuel..."
source venv/bin/activate

# Appliquez les migrations
echo "Création de la base de données..."
python manage.py migrate

# Initialisez les données
echo "Initialisation des données..."
python manage.py init_db

# Démarrez le serveur
echo ""
echo "================================================================"
echo "Démarrage du serveur Django..."
echo "Accédez à http://localhost:8000"
echo ""
echo "Identifiants par défaut:"
echo "Admin: admin_eglise / admin_eglise_2025"
echo "Membre: membre_eglise / membre_eglise_2025"
echo "================================================================"
echo ""
python manage.py runserver
