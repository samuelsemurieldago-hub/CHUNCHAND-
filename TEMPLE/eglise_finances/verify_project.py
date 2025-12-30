#!/usr/bin/env python3
"""
Script de vérification - Gestion Financière d'Église
Vérifie que tous les fichiers nécessaires sont en place
"""

import os
import sys
from pathlib import Path

# Couleurs pour terminal
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def check_file(path, description=""):
    """Vérifier qu'un fichier existe"""
    if os.path.exists(path):
        print(f"{GREEN}✓{RESET} {path}" + (f" - {description}" if description else ""))
        return True
    else:
        print(f"{RED}✗{RESET} {path}" + (f" - {description}" if description else ""))
        return False

def check_directory(path, description=""):
    """Vérifier qu'un répertoire existe"""
    if os.path.isdir(path):
        print(f"{GREEN}✓{RESET} {path}/ - {description}")
        return True
    else:
        print(f"{RED}✗{RESET} {path}/ - {description}")
        return False

def main():
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}Vérification du projet - Gestion Financière d'Église{RESET}")
    print(f"{BLUE}{'='*60}{RESET}\n")
    
    results = []
    
    # Répertoire racine
    print(f"{YELLOW}📁 Répertoires principaux:{RESET}")
    results.append(check_directory("eglise_finances", "Configuration Django"))
    results.append(check_directory("gestion", "Application principale"))
    print()
    
    # Fichiers de configuration
    print(f"{YELLOW}⚙️  Fichiers de configuration:{RESET}")
    results.append(check_file("manage.py", "Point d'entrée Django"))
    results.append(check_file("requirements.txt", "Dépendances Python"))
    results.append(check_file(".gitignore", "Configuration Git"))
    print()
    
    # Configuration Django
    print(f"{YELLOW}🔧 Configuration Django:{RESET}")
    results.append(check_file("eglise_finances/__init__.py"))
    results.append(check_file("eglise_finances/settings.py", "Paramètres"))
    results.append(check_file("eglise_finances/urls.py", "Routes principales"))
    results.append(check_file("eglise_finances/asgi.py", "Configuration ASGI"))
    results.append(check_file("eglise_finances/wsgi.py", "Configuration WSGI"))
    print()
    
    # Application gestion
    print(f"{YELLOW}📦 Application gestion:{RESET}")
    results.append(check_file("gestion/__init__.py"))
    results.append(check_file("gestion/models.py", "6 modèles"))
    results.append(check_file("gestion/views.py", "Vues"))
    results.append(check_file("gestion/urls.py", "Routes"))
    results.append(check_file("gestion/forms.py", "Formulaires"))
    results.append(check_file("gestion/admin.py", "Admin Django"))
    results.append(check_file("gestion/apps.py", "Configuration"))
    print()
    
    # Templates
    print(f"{YELLOW}📄 Templates HTML:{RESET}")
    results.append(check_directory("gestion/templates", "Templates"))
    results.append(check_file("gestion/templates/gestion/base.html", "Template de base"))
    results.append(check_file("gestion/templates/gestion/login.html", "Page login"))
    results.append(check_file("gestion/templates/gestion/pdf_template.html", "Template PDF"))
    results.append(check_directory("gestion/templates/gestion/admin", "Templates admin"))
    results.append(check_file("gestion/templates/gestion/admin/dashboard.html"))
    results.append(check_file("gestion/templates/gestion/admin/liste_membres.html"))
    results.append(check_file("gestion/templates/gestion/admin/detail_membre.html"))
    results.append(check_file("gestion/templates/gestion/admin/form_cotisation.html"))
    results.append(check_file("gestion/templates/gestion/admin/form_don.html"))
    results.append(check_file("gestion/templates/gestion/admin/form_emprunt.html"))
    results.append(check_file("gestion/templates/gestion/admin/form_remboursement.html"))
    results.append(check_directory("gestion/templates/gestion/member", "Templates membre"))
    results.append(check_file("gestion/templates/gestion/member/dashboard.html"))
    print()
    
    # Fichiers statiques
    print(f"{YELLOW}🎨 Fichiers statiques:{RESET}")
    results.append(check_directory("gestion/static", "Fichiers statiques"))
    print()
    
    # Management commands
    print(f"{YELLOW}🚀 Commandes Django:{RESET}")
    results.append(check_directory("gestion/management", "Management"))
    results.append(check_directory("gestion/management/commands", "Commands"))
    results.append(check_file("gestion/management/commands/init_db.py", "Initialisation BD"))
    print()
    
    # Template tags
    print(f"{YELLOW}🏷️  Template tags:{RESET}")
    results.append(check_directory("gestion/templatetags", "Template tags"))
    results.append(check_file("gestion/templatetags/custom_filters.py", "Filtres personnalisés"))
    print()
    
    # Migrations
    print(f"{YELLOW}🗄️  Base de données:{RESET}")
    results.append(check_directory("gestion/migrations", "Migrations"))
    results.append(check_file("gestion/migrations/__init__.py"))
    print()
    
    # Documentation
    print(f"{YELLOW}📖 Documentation:{RESET}")
    results.append(check_file("README.md", "Guide complet"))
    results.append(check_file("USAGE_GUIDE.md", "Guide d'utilisation"))
    results.append(check_file("DEPLOYMENT.md", "Guide déploiement"))
    results.append(check_file("PROJECT_SUMMARY.md", "Résumé du projet"))
    results.append(check_file("FILE_INDEX.md", "Index des fichiers"))
    results.append(check_file("COMMANDS.md", "Commandes essentielles"))
    print()
    
    # Scripts de démarrage
    print(f"{YELLOW}⚡ Scripts de démarrage:{RESET}")
    results.append(check_file("start.bat", "Démarrage Windows"))
    results.append(check_file("start.sh", "Démarrage Linux/Mac"))
    print()
    
    # Résumé
    print(f"{BLUE}{'='*60}{RESET}")
    total = len(results)
    passed = sum(results)
    failed = total - passed
    
    percentage = (passed / total) * 100 if total > 0 else 0
    
    print(f"\n{BLUE}📊 Résumé:{RESET}")
    print(f"  {GREEN}✓ {passed}{RESET} fichier(s)/dossier(s) trouvé(s)")
    print(f"  {RED}✗ {failed}{RESET} fichier(s)/dossier(s) manquant(s)")
    print(f"  Complétude: {GREEN if percentage == 100 else YELLOW}{percentage:.1f}%{RESET}")
    
    if percentage == 100:
        print(f"\n{GREEN}✓ TOUS LES FICHIERS SONT EN PLACE!{RESET}")
        print(f"{GREEN}✓ Le projet est prêt à être utilisé.{RESET}\n")
        return 0
    else:
        print(f"\n{RED}✗ Certains fichiers sont manquants.{RESET}\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())
