"""
Script pour initialiser les données de la base de données
- Créer les groupes (Administrateurs, Membres)
- Créer les catégories
- Créer les utilisateurs de test
- Créer les membres de test
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from gestion.models import Categorie, Membre
from django.conf import settings


class Command(BaseCommand):
    help = 'Initialise la base de données avec les données de base'

    def handle(self, *args, **options):
        # Créer les groupes
        admin_group, _ = Group.objects.get_or_create(name='Administrateurs')
        member_group, _ = Group.objects.get_or_create(name='Membres')
        self.stdout.write(self.style.SUCCESS('✓ Groupes créés'))

        # Créer les catégories
        categories_data = [
            {
                'nom': 'Travailleurs / Fonctionnaires',
                'montant_objectif': 500000,
                'frequence': '2ans',
                'description': 'Pour les salariés du secteur public et privé'
            },
            {
                'nom': 'Secteur Informel',
                'montant_objectif': 300000,
                'frequence': '2ans',
                'description': 'Pour les travailleurs du secteur informel'
            },
            {
                'nom': 'Sans emploi',
                'montant_objectif': 200000,
                'frequence': 'aucune',
                'description': 'Pour les personnes sans emploi (pas d\'obligation stricte)'
            },
            {
                'nom': 'Donateurs',
                'montant_objectif': 0,
                'frequence': 'libre',
                'description': 'Pour les donateurs sans objectif spécifique'
            },
        ]

        for data in categories_data:
            cat, created = Categorie.objects.get_or_create(
                nom=data['nom'],
                defaults={
                    'montant_objectif': data['montant_objectif'],
                    'frequence': data['frequence'],
                    'description': data['description']
                }
            )
            if created:
                self.stdout.write(f'✓ Catégorie créée: {cat.nom}')
            else:
                self.stdout.write(f'✓ Catégorie existante: {cat.nom}')

        # Créer l'utilisateur administrateur
        admin_user, created = User.objects.get_or_create(
            username='admin_eglise',
            defaults={
                'email': 'admin@eglise.com',
                'first_name': 'Admin',
                'last_name': 'Église',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            admin_user.set_password(settings.SHARED_ADMIN_PASSWORD)
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('✓ Utilisateur admin créé'))
        else:
            self.stdout.write('✓ Utilisateur admin existant')

        # Ajouter l'admin au groupe Administrateurs
        admin_group.user_set.add(admin_user)

        # Créer un utilisateur membre de test
        member_user, created = User.objects.get_or_create(
            username='membre_eglise',
            defaults={
                'email': 'membre@eglise.com',
                'first_name': 'Jean',
                'last_name': 'Dupont',
            }
        )
        if created:
            member_user.set_password(settings.SHARED_MEMBER_PASSWORD)
            member_user.save()
            self.stdout.write(self.style.SUCCESS('✓ Utilisateur membre créé'))
        else:
            self.stdout.write('✓ Utilisateur membre existant')

        # Ajouter le membre au groupe Membres
        member_group.user_set.add(member_user)

        # Créer un profil membre pour l'utilisateur membre
        categorie_travail = Categorie.objects.get(nom='Travailleurs / Fonctionnaires')
        membre, created = Membre.objects.get_or_create(
            user=member_user,
            defaults={
                'numero_membre': 'MBR001',
                'categorie': categorie_travail,
                'telephone': '+243812345678',
                'adresse': 'Kinshasa, RDC',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Profil membre créé'))
        else:
            self.stdout.write('✓ Profil membre existant')

        # Créer quelques autres membres de test
        test_members_data = [
            {
                'username': 'marie_martin',
                'first_name': 'Marie',
                'last_name': 'Martin',
                'numero_membre': 'MBR002',
                'categorie': 'Secteur Informel',
            },
            {
                'username': 'pierre_bernard',
                'first_name': 'Pierre',
                'last_name': 'Bernard',
                'numero_membre': 'MBR003',
                'categorie': 'Travailleurs / Fonctionnaires',
            },
            {
                'username': 'anne_claire',
                'first_name': 'Anne',
                'last_name': 'Claire',
                'numero_membre': 'MBR004',
                'categorie': 'Sans emploi',
            },
        ]

        for data in test_members_data:
            user, created = User.objects.get_or_create(
                username=data['username'],
                defaults={
                    'first_name': data['first_name'],
                    'last_name': data['last_name'],
                    'email': f"{data['username']}@eglise.com"
                }
            )
            if created:
                user.set_password('password123')
                user.save()
                member_group.user_set.add(user)

            categorie = Categorie.objects.get(nom=data['categorie'])
            membre, created = Membre.objects.get_or_create(
                user=user,
                defaults={
                    'numero_membre': data['numero_membre'],
                    'categorie': categorie,
                }
            )
            if created:
                self.stdout.write(f"✓ Membre créé: {user.get_full_name()}")

        self.stdout.write(self.style.SUCCESS('\n✓ Initialisation terminée avec succès!'))
        self.stdout.write('\nIdentifiants de connexion:')
        self.stdout.write(f'Admin: admin_eglise / {settings.SHARED_ADMIN_PASSWORD}')
        self.stdout.write(f'Membre: membre_eglise / {settings.SHARED_MEMBER_PASSWORD}')
