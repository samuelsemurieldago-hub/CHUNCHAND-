# ⚡ DÉMARRAGE RAPIDE - 5 MINUTES

## 🎯 Objectif
Lancer l'application Gestion Financière d'Église et accéder à la page de connexion.

---

## 📍 Localisation
```
C:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances\
```

---

## ⚡ Option 1: Script automatique (RECOMMANDÉ)

### Windows
```bash
# 1. Ouvrir le terminal dans le dossier du projet
cd C:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances

# 2. Lancer le script
start.bat
```

### Linux/Mac
```bash
# 1. Naviguer vers le projet
cd ~/TEMPLE/eglise_finances

# 2. Lancer le script
bash start.sh
```

**Le serveur démarre automatiquement. Ouvrez: http://localhost:8000**

---

## ⚡ Option 2: Commandes manuelles

### Étape 1: Préparer l'environnement
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Étape 2: Installer les dépendances
```bash
pip install -r requirements.txt
```

### Étape 3: Créer la base de données
```bash
python manage.py migrate
```

### Étape 4: Initialiser les données
```bash
python manage.py init_db
```

Vous verrez:
```
✓ Groupes créés
✓ Catégories créées
✓ Utilisateur admin créé
✓ Utilisateur membre créé
✓ Initialisation terminée avec succès!

Identifiants de connexion:
Admin: admin_eglise / admin_eglise_2025
Membre: membre_eglise / membre_eglise_2025
```

### Étape 5: Lancer le serveur
```bash
python manage.py runserver
```

Vous verrez:
```
Starting development server at http://127.0.0.1:8000/
```

---

## 🌐 Accès à l'application

### Page d'accueil
```
http://localhost:8000
```

### Interface admin Django
```
http://localhost:8000/admin
```

---

## 🔐 Identifiants de test

### Administrateur
- **Identifiant**: `admin_eglise`
- **Mot de passe**: `admin_eglise_2025`
- **Rôle**: Administrateur

### Membre
- **Identifiant**: `membre_eglise`
- **Mot de passe**: `membre_eglise_2025`
- **Rôle**: Membre

---

## ✅ Checklist de démarrage

- [ ] Terminal/PowerShell ouvert dans `C:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances\`
- [ ] Environnement virtuel activé (vous devez voir `(venv)` dans le terminal)
- [ ] Dépendances installées (`pip install -r requirements.txt`)
- [ ] Base de données créée (`python manage.py migrate`)
- [ ] Données initialisées (`python manage.py init_db`)
- [ ] Serveur lancé (`python manage.py runserver`)
- [ ] Browser ouvert sur `http://localhost:8000`

---

## 🎓 Premiers pas dans l'application

### Pour un administrateur:
1. Allez sur http://localhost:8000
2. Sélectionnez rôle **"Administrateur"**
3. Entrez: admin_eglise / admin_eglise_2025
4. Vous voir le **Dashboard Admin** avec statistiques
5. Cliquez sur **"Membres"** pour voir la liste

### Pour un membre:
1. Allez sur http://localhost:8000
2. Sélectionnez rôle **"Membre"**
3. Entrez: membre_eglise / membre_eglise_2025
4. Vous verrez votre **Dashboard Personnel**
5. Voir votre progression en %

---

## 🆘 Troubleshooting rapide

### Problème: "module django not found"
```bash
pip install -r requirements.txt
```

### Problème: "port 8000 already in use"
```bash
python manage.py runserver 8080
# Puis accédez à http://localhost:8080
```

### Problème: "database error"
```bash
python manage.py migrate
python manage.py init_db
```

### Problème: Connexion impossible
- Vérifiez que vous êtes à http://localhost:8000 (pas /admin)
- Vérifiez les identifiants (attention à la casse)
- Vérifiez que le serveur tourne (vous devez voir "Starting development server")

---

## 📚 Ressources

- **README.md** - Documentation complète (📖 Lire après démarrage)
- **USAGE_GUIDE.md** - Guide d'utilisation (👥 Tutoriels et cas d'usage)
- **COMMANDS.md** - Commandes essentielles (⚙️ Commandes Django)
- **PROJECT_SUMMARY.md** - Résumé du projet (📊 Vue d'ensemble technique)

---

## ✨ Prochaines étapes

Après le démarrage initial:

1. ✅ **Explorer l'interface admin**: Gérez les membres, opérations financières
2. ✅ **Tester l'interface membre**: Consultez le dashboard personnel
3. ✅ **Générer des rapports**: Téléchargez un PDF
4. ✅ **Consulter la documentation**: Lire README.md pour plus de détails
5. ✅ **Adapter les données**: Remplacez les données de test par réelles

---

## 🔑 Points importants

⚠️ **À retenir**:
- Les **cotisations** doivent être **validées** par l'admin pour compter
- Les **mots de passe par défaut** doivent être changés en production
- La base de données est **SQLite** (fichier db.sqlite3)
- Les fichiers sont dans le dossier `gestion/`

---

**Durée attendue**: 5 minutes ⏱️
**Niveau de difficulté**: Très facile 🟢
**Prérequis**: Python 3.8+

---

**Bon démarrage! 🚀**
