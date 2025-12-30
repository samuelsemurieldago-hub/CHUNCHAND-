# 🧪 TESTS UNITAIRES - Guide d'exécution

## Option 1️⃣ : Lancer les tests (Windows batch)
Double-cliquez sur:
```
run_tests.bat
```

## Option 2️⃣ : Lancer les tests (PowerShell)
```powershell
cd "c:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances"
python manage.py test gestion.tests_new --verbosity=2
```

## Option 3️⃣ : Lancer les tests (Python)
```powershell
cd "c:\Users\HP 640 G5\Desktop\TEMPLE\eglise_finances"
python run_tests_new.py
```

---

## 📋 Tests inclus

### ✅ CategorieTestCase
- `test_creation_categorie` — Vérifier qu'une catégorie peut être créée

### ✅ MembreTestCase
- `test_creation_membre` — Vérifier qu'un membre peut être créé
- `test_get_total_cotise` — Calculer le total cotisé
- `test_get_pourcentage_progression` — Calculer le % de progression
- `test_get_solde_cotisation` — Calculer le solde de cotisation
- `test_get_total_verse` — Calculer le total versé

### ✅ CotisationTestCase
- `test_creation_cotisation` — Vérifier qu'une cotisation peut être créée
- `test_validation_cotisation` — Vérifier la validation d'une cotisation

### ✅ DonTestCase
- `test_creation_don` — Vérifier qu'un don peut être créé
- `test_get_total_dons` — Calculer le total des dons

### ✅ AuthenticationTestCase
- `test_admin_authentication` — Vérifier l'authentification admin
- `test_member_authentication` — Vérifier l'authentification membre

---

## 🎯 Résultat attendu

Tous les tests doivent passer (OK):
```
✓ test_creation_categorie
✓ test_creation_membre
✓ test_get_total_cotise
✓ test_get_pourcentage_progression
✓ test_get_solde_cotisation
✓ test_get_total_verse
✓ test_creation_cotisation
✓ test_validation_cotisation
✓ test_creation_don
✓ test_get_total_dons
✓ test_admin_authentication
✓ test_member_authentication

----
Ran 12 tests in X.XXXs

OK
```
