# 🏛️ Gestion Financière d'Église - Application Django

Une application web complète pour la gestion financière d'une église, permettant aux administrateurs de gérer les finances et aux membres de suivre leurs contributions.

## 🎯 Fonctionnalités principales

### 👨‍💼 Administrateurs
- **Tableau de bord global** avec statistiques financières
- **Gestion complète des membres** (création, édition, recherche)
- **Gestion des opérations financières**:
  - Cotisations (avec validation)
  - Dons
  - Emprunts et remboursements
- **Génération de rapports PDF** individuels
- **Export des données en Excel**
- **Statistiques par catégorie, mois et année**
- **Alertes et suivi des retards**

### 👥 Membres
- **Tableau de bord personnel** avec vue d'ensemble financière
- **Suivi de la progression** (barres de progression %)
- **Historique des transactions** (cotisations, dons, emprunts)
- **Téléchargement de PDF récapitulatif** personnel
- **Interface responsive et moderne**

## 📊 Structure des données

### Catégories de membres
| Catégorie | Montant | Fréquence | Notes |
|-----------|---------|-----------|-------|
| Travailleurs/Fonctionnaires | 500 000 FCFA | 2 ans | Contributions progressives autorisées |
| Secteur Informel | 300 000 FCFA | 2 ans | Contributions progressives autorisées |
| Sans emploi | 200 000 FCFA | Aucune | Pas d'obligation stricte |
| Donateurs | Libre | Libre | Sans objectif spécifique |

### Types d'opérations
- **Cotisation**: Paiement pour atteindre l'objectif (cumulatif)
- **Don**: Contribution libre, non liée à la progression
- **Emprunt**: Somme donnée par l'église (devient une dette)
- **Remboursement**: Paiement d'un emprunt (diminue la dette)

## 🛠️ Installation

### 1. Prérequis
- Python 3.8+
- pip
- virtualenv (recommandé)

### 2. Création de l'environnement virtuel
```bash
cd eglise_finances
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Installation des dépendances
```bash
pip install -r requirements.txt
```

### 4. Migrations de la base de données
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Initialisation des données
```bash
python manage.py init_db
```

### 6. Lancement du serveur
```bash
python manage.py runserver
```

Accédez à l'application à `http://localhost:8000`

## 🔐 Identifiants par défaut

### Administrateur
- **Identifiant**: `admin_eglise`
- **Mot de passe**: `admin_eglise_2025`

### Membre
- **Identifiant**: `membre_eglise`
- **Mot de passe**: `membre_eglise_2025`

⚠️ **Changez ces identifiants en production!**

## 📁 Structure du projet

```
eglise_finances/
├── eglise_finances/          # Configuration Django
│   ├── settings.py           # Paramètres
│   ├── urls.py               # Routes principales
│   └── wsgi.py
├── gestion/                  # Application principale
│   ├── models.py             # Modèles de base de données
│   ├── views.py              # Vues et logique métier
│   ├── forms.py              # Formulaires Django
│   ├── admin.py              # Interface admin
│   ├── urls.py               # Routes
│   ├── templates/            # Templates HTML
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── pdf_template.html
│   │   ├── admin/            # Templates administrateur
│   │   └── member/           # Templates membres
│   ├── static/               # Fichiers statiques (CSS, JS)
│   └── management/
│       └── commands/
│           └── init_db.py    # Initialisation BD
├── manage.py                 # Gestion Django
└── requirements.txt          # Dépendances Python
```

## 💾 Modèles de données

### Categorie
- `nom`: Nom de la catégorie
- `montant_objectif`: Objectif en FCFA
- `frequence`: Fréquence de paiement
- `description`: Description

### Membre
- `user`: Lien avec utilisateur Django
- `categorie`: Catégorie du membre
- `numero_membre`: Numéro unique
- `telephone`: Contact
- `adresse`: Adresse
- `is_actif`: Statut actif/inactif
- Méthodes de calcul: `get_total_cotise()`, `get_solde_cotisation()`, `get_pourcentage_progression()`, etc.

### Cotisation / Don / Emprunt / Remboursement
- Historique complet des transactions
- Gestion des statuts (attente, confirmée, refusée)
- Références de transaction
- Dates de paiement
- Notes administrateur

## 📊 Calculs automatiques

```
Total versé = Cotisations confirmées + Remboursements
Solde cotisation = Objectif - Total cotisé
Solde emprunt = Emprunt total - Remboursements
% progression = (Total cotisé ÷ Objectif) × 100
```

## 🔒 Sécurité

- ✅ Authentification Django native (`@login_required`)
- ✅ Système de rôles avec groupes (Administrateurs/Membres)
- ✅ Permissions granulaires par vue
- ✅ Validation des formulaires
- ✅ Protection CSRF
- ✅ Sessions sécurisées
- ✅ Accès membres lecture seule

## 📄 Génération PDF

L'application utilise **WeasyPrint** pour générer des PDF récapitulatifs:
- Récapitulatif personnel avec progression
- Historique complet des transactions
- Format professionnel imprimable

Installation: `pip install WeasyPrint`

## 📤 Export Excel

Exporte les données principales en fichier Excel:
- Liste des membres avec progression
- Historique complet des cotisations
- Statistiques par catégorie

Installation: `pip install openpyxl`

## 🌐 Interface utilisateur

### Technologies
- **Frontend**: Bootstrap 5 (responsive)
- **Icons**: Bootstrap Icons
- **Charts**: Chart.js
- **Backend**: Django avec templates HTML

### Thème
- Couleur primaire: Bleu église (#1a5490)
- Couleur secondaire: Or (#ffc107)
- Design professionnel et accessible

## 📈 Statut du projet

Projet complété avec:
- ✅ Structure Django complète
- ✅ Modèles et migrations
- ✅ Système d'authentification
- ✅ Vues et URLs
- ✅ Templates HTML (admin + membres)
- ✅ Génération PDF
- ✅ Export Excel
- ✅ Données de test

## 📝 Licence

Propriétaire - Tous droits réservés

## 👨‍💻 Support

Pour toute question ou problème, contactez l'administrateur.

---

**Dernière mise à jour**: Décembre 2025
