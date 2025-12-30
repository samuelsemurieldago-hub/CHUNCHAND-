# 📖 Guide d'utilisation - Gestion Financière d'Église

## 🚀 Démarrage rapide

### Windows
```bash
start.bat
```

### Linux/Mac
```bash
bash start.sh
```

Puis accédez à: **http://localhost:8000**

---

## 👨‍💼 Guide Administrateur

### 1. Connexion
- Allez à `http://localhost:8000`
- Sélectionnez le rôle **"Administrateur"**
- Identifiant: `admin_eglise`
- Mot de passe: `admin_eglise_2025`

### 2. Dashboard Administrateur
Vous verrez:
- **Statistiques globales**: Nombre de membres, catégories, cotisations en attente
- **Récapitulatif financier**: Total cotisé, dons, dettes
- **Graphique des recettes**: Évolution mensuelle
- **Top 10 contributeurs**: Classement des membres les plus actifs
- **Alertes**: Membres inactifs, retards de paiement

### 3. Gestion des membres
#### Consulter la liste des membres
- Cliquez sur **"Membres"** dans le menu
- Vous verrez tous les membres avec:
  - Numéro de membre
  - Catégorie
  - Total cotisé
  - Barre de progression
  - Statut (Actif/Inactif)

#### Filtrer les membres
- **Recherche**: Entrez un nom, numéro ou identifiant
- **Catégorie**: Filtrez par type de membre
- **Statut**: Affichez uniquement les actifs ou inactifs

#### Consulter le détail d'un membre
- Cliquez sur le bouton **"Détail"** pour voir:
  - Informations personnelles
  - Progression de la cotisation (barre %)
  - Historique des cotisations
  - Historique des dons
  - Historique des emprunts

### 4. Enregistrer des opérations financières

#### Ajouter une cotisation
1. Cliquez sur **"Détail"** du membre
2. Cliquez sur **"+ Cotisation"**
3. Remplissez:
   - **Montant**: Somme cotisée
   - **Date de paiement**: Date du paiement
   - **Référence**: (Optionnel) Numéro de transaction
   - **Notes**: (Optionnel) Commentaires
4. Cliquez **"Enregistrer"**
5. **Important**: La cotisation est en "attente" par défaut. Vous devez la **valider** pour qu'elle compte

#### Valider une cotisation
1. Allez au détail du membre
2. Dans la liste des cotisations, cliquez sur le badge **"En attente"**
3. La cotisation devient **"Confirmée"** et compte pour la progression

#### Ajouter un don
1. Cliquez sur **"+ Don"**
2. Remplissez:
   - **Montant**
   - **Date**
   - **Description**: (ex: Réparation église)
3. Le don s'ajoute immédiatement (sans validation)

#### Ajouter un emprunt
1. Cliquez sur **"+ Emprunt"**
2. Remplissez:
   - **Montant**: Somme empruntée
   - **Date de l'emprunt**
   - **Date prévue de remboursement**: (Optionnel)
   - **Description**: Motif de l'emprunt
3. L'emprunt est enregistré

#### Enregistrer un remboursement
1. Au détail du membre, dans la section Emprunts
2. Cliquez sur l'emprunt
3. Cliquez **"+ Remboursement"**
4. Remplissez:
   - **Montant** du remboursement
   - **Date**
5. Le solde de l'emprunt se met à jour automatiquement

### 5. Générer des rapports

#### PDF d'un membre
1. Allez au détail du membre
2. Cliquez **"📄 PDF"**
3. Un PDF s'ouvre avec un récapitulatif complet:
   - Infos personnelles
   - Progression de cotisation
   - Historique complet
   - Soldes (cotisation, emprunt)

#### Export Excel
1. Cliquez sur **"Exporter Excel"** dans le menu
2. Un fichier `Export_Finances.xlsx` est téléchargé avec:
   - Feuille 1: Liste des membres avec progression
   - Feuille 2: Toutes les cotisations

### 6. Cas d'usage courants

#### 📝 Un nouveau membre arrive
1. Admin Django: Créez un utilisateur (username + mot de passe)
2. Affectez-le au groupe **"Membres"**
3. Créez un profil membre (numéro, catégorie, etc.)
4. Le membre peut maintenant se connecter

#### 💰 Un membre paie sa cotisation
1. Allez à son détail
2. Cliquez **"+ Cotisation"**
3. Entrez le montant et la date
4. La cotisation est en "attente"
5. Validez-la en cliquant sur le badge "En attente"
6. Le total et la progression se mettent à jour ✅

#### 📊 Vérifier la progression d'un membre
1. Allez à son détail
2. Vous voyez:
   - Barre de progression (%)
   - Montant versé / Objectif
   - Solde restant

#### 🏦 Un membre emprunte de l'argent
1. Cliquez **"+ Emprunt"**
2. Entrez le montant et la description
3. Montrez-lui le statut dans son dashboard

#### 💸 Un membre rembourse un emprunt
1. Allez à son détail
2. Dans Emprunts, cliquez l'emprunt
3. Cliquez **"+ Remboursement"**
4. Entrez le montant
5. Le solde se met à jour automatiquement

---

## 👥 Guide Membre

### 1. Connexion
- Allez à `http://localhost:8000`
- Sélectionnez le rôle **"Membre"**
- Identifiant: `membre_eglise`
- Mot de passe: `membre_eglise_2025`

### 2. Tableau de bord personnel
Vous verrez:
- **Infos de votre catégorie**: Nom, numéro, objectif
- **Barre de progression**: Votre avancement en %
- **Récapitulatif**:
  - Montant versé (cotisations)
  - Objectif de votre catégorie
  - Solde restant
- **Historique des cotisations**: Dates, montants, statuts
- **Dons**: Si vous en avez fait
- **Emprunts**: Si vous en avez

### 3. Suivi de progression
- La **barre de progression** indique votre avancement
- Exemple: Si vous devez cotiser 500 000 FCFA et vous avez payé 250 000, vous êtes à **50%**
- Seules les cotisations **confirmées** comptent

### 4. Télécharger votre PDF
1. Cliquez sur **"📄 Télécharger PDF"**
2. Un PDF est généré avec votre récapitulatif complet
3. Vous pouvez l'imprimer ou l'envoyer

### 5. Vérifications possibles
- ✅ Voir votre progression exacte en %
- ✅ Consulter votre historique complet
- ✅ Vérifier vos montants versés
- ✅ Voir votre solde restant
- ✅ Télécharger un récapitulatif officiel
- ❌ Les membres ne peuvent pas modifier les données

---

## 🔧 Dépannage

### Problème: Connexion impossible
**Solution**: Assurez-vous que:
1. Le serveur Django tourne: `python manage.py runserver`
2. Vous êtes à `http://localhost:8000` (pas `http://localhost:8000/admin`)
3. Les identifiants correspondent au rôle sélectionné

### Problème: Les données n'apparaissent pas
**Solution**:
1. Avez-vous lancé les migrations? `python manage.py migrate`
2. Avez-vous initialisé les données? `python manage.py init_db`
3. Rechargez la page (F5)

### Problème: PDF ne télécharge pas
**Solution**:
1. Vérifiez que WeasyPrint est installé: `pip install WeasyPrint`
2. Vérifiez que les templates existent
3. Vérifiez la console Django pour les erreurs

### Problème: Cotisations en attente bloquent la progression
**Solution**:
- Les cotisations doivent être **validées** pour compter
- Allez au détail du membre et validez les cotisations

---

## 📚 Exemples pratiques

### Exemple 1: Pierre cotise pour la première fois
1. **Admin**: Création du membre Pierre (catégorie: Travailleurs - 500 000 FCFA)
2. **Admin**: Ajoute une cotisation de 100 000 FCFA
3. **Admin**: Valide la cotisation ✅
4. **Pierre**: Se connecte, voit 100 000 / 500 000 (20%)
5. **Pierre**: Télécharge son PDF

### Exemple 2: Marie doit 3 mois de cotisations
1. **Admin**: Ajoute 3 cotisations de 50 000 chacune
2. **Admin**: Les valide une par une
3. **Marie**: Son total est maintenant 150 000
4. **Marie**: Peut voir qu'elle doit encore 150 000 pour atteindre l'objectif

### Exemple 3: Un membre emprunte pour une urgence
1. **Admin**: Crée un emprunt de 200 000 FCFA pour Jean
2. **Admin**: Jean rembourse 50 000
3. **Admin**: Ajoute un remboursement de 50 000
4. **Jean**: Voit qu'il doit encore 150 000 (solde)

---

## 💡 Conseils

✅ **Bonnes pratiques**:
- Validez les cotisations dès réception du paiement
- Entrez les références de transaction pour traçabilité
- Faites des sauvegardes régulières
- Exportez les données en Excel mensuel
- Générez les PDFs pour archivage

❌ **À éviter**:
- Ne partage pas les identifiants d'administrateur
- Ne supprimez pas les données sans sauvegarde
- Ne modifiez pas directement la base de données
- Ne changez pas les données d'un membre sans le notifier

---

## 📞 Support

Pour un problème ou une question:
1. Consultez le README.md
2. Vérifiez les logs: `python manage.py runserver` affiche les erreurs
3. Contactez l'administrateur technique

**Dernière mise à jour**: Décembre 2025
