# Configuration de développement pour Gestion Financière Église

## Variables d'environnement (.env)
Créez un fichier `.env` à la racine du projet:

```
DEBUG=True
SECRET_KEY=your-secret-key-here-change-in-production
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3

# Mots de passe partagés (changez en production!)
ADMIN_PASSWORD=admin_eglise_2025
MEMBER_PASSWORD=membre_eglise_2025

# Email (optionnel pour envoi d'emails)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password

# Base de données PostgreSQL en production
# DATABASE_URL=postgresql://user:password@localhost:5432/eglise_finances
```

## Déploiement en production

### Étapes
1. Changez `DEBUG=False` dans settings.py
2. Générez une nouvelle `SECRET_KEY`
3. Configurez `ALLOWED_HOSTS`
4. Utilisez PostgreSQL au lieu de SQLite
5. Configurez les variables d'environnement
6. Collectez les fichiers statiques: `python manage.py collectstatic`
7. Utilisez Gunicorn comme serveur WSGI
8. Configurez un serveur Nginx en reverse proxy
9. Activez HTTPS/SSL

### Serveur de développement
```bash
python manage.py runserver 0.0.0.0:8000
```

### Serveur de production (avec Gunicorn)
```bash
pip install gunicorn
gunicorn eglise_finances.wsgi:application --bind 0.0.0.0:8000
```

## Points importants

⚠️ **SÉCURITÉ**:
- Changez les mots de passe partagés (actuellement: admin_eglise_2025 et membre_eglise_2025)
- Générez une nouvelle SECRET_KEY pour production
- N'exposez jamais .env sur Git
- Utilisez HTTPS en production
- Configurez les permissions CORS si nécessaire
- Limitez les tentatives de connexion

## Maintenance

### Sauvegardes
```bash
# Exporter les données
python manage.py dumpdata > backup.json

# Importer les données
python manage.py loaddata backup.json
```

### Nettoyage
```bash
# Supprimer les sessions expirées
python manage.py clearsessions

# Supprimer les fichiers statiques
python manage.py collectstatic --clear
```
