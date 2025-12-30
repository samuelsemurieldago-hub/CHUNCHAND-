from django.test import TestCase
from django.contrib.auth.models import User, Group
from gestion.models import Categorie, Membre, Cotisation, Don


class CategorieTestCase(TestCase):
    """Tests pour le modèle Categorie"""

    def setUp(self):
        """Créer une catégorie de test"""
        self.categorie = Categorie.objects.create(
            nom="Travailleurs",
            montant_objectif=500000,
            frequence="2ans"
        )

    def test_creation_categorie(self):
        """Vérifier qu'une catégorie peut être créée"""
        self.assertEqual(self.categorie.nom, "Travailleurs")
        self.assertEqual(self.categorie.montant_objectif, 500000)


class MembreTestCase(TestCase):
    """Tests pour le modèle Membre"""

    def setUp(self):
        """Créer un membre de test"""
        self.user = User.objects.create_user(
            username="testmembre",
            password="testpass123"
        )
        self.categorie = Categorie.objects.create(
            nom="Travailleurs",
            montant_objectif=500000,
            frequence="2ans"
        )
        self.membre = Membre.objects.create(
            user=self.user,
            numero_membre="MBR001",
            categorie=self.categorie
        )

    def test_creation_membre(self):
        """Vérifier qu'un membre peut être créé"""
        self.assertEqual(self.membre.numero_membre, "MBR001")
        self.assertEqual(self.membre.categorie.nom, "Travailleurs")

    def test_get_total_cotise(self):
        """Vérifier le calcul du total cotisé"""
        # Sans cotisation
        self.assertEqual(self.membre.get_total_cotise(), 0)

        # Avec une cotisation confirmée
        cotisation = Cotisation.objects.create(
            membre=self.membre,
            montant=100000,
            statut="confirme"
        )
        self.assertEqual(self.membre.get_total_cotise(), 100000)

    def test_get_pourcentage_progression(self):
        """Vérifier le calcul du pourcentage de progression"""
        # 0% au départ
        self.assertEqual(self.membre.get_pourcentage_progression(), 0)

        # 50% après une cotisation de moitié
        Cotisation.objects.create(
            membre=self.membre,
            montant=250000,
            statut="confirme"
        )
        self.assertEqual(self.membre.get_pourcentage_progression(), 50)

    def test_get_solde_cotisation(self):
        """Vérifier le calcul du solde de cotisation"""
        # Solde complet au départ
        self.assertEqual(self.membre.get_solde_cotisation(), 500000)

        # Solde réduit après cotisation
        Cotisation.objects.create(
            membre=self.membre,
            montant=100000,
            statut="confirme"
        )
        self.assertEqual(self.membre.get_solde_cotisation(), 400000)

    def test_get_total_verse(self):
        """Vérifier le calcul du total versé"""
        # Sans cotisation
        self.assertEqual(self.membre.get_total_verse(), 0)

        # Avec une cotisation confirmée
        Cotisation.objects.create(
            membre=self.membre,
            montant=100000,
            statut="confirme"
        )
        self.assertEqual(self.membre.get_total_verse(), 100000)


class CotisationTestCase(TestCase):
    """Tests pour le modèle Cotisation"""

    def setUp(self):
        """Créer une cotisation de test"""
        self.user = User.objects.create_user(
            username="testmembre",
            password="testpass123"
        )
        self.categorie = Categorie.objects.create(
            nom="Travailleurs",
            montant_objectif=500000,
            frequence="2ans"
        )
        self.membre = Membre.objects.create(
            user=self.user,
            numero_membre="MBR001",
            categorie=self.categorie
        )
        self.cotisation = Cotisation.objects.create(
            membre=self.membre,
            montant=100000,
            statut="attente"
        )

    def test_creation_cotisation(self):
        """Vérifier qu'une cotisation peut être créée"""
        self.assertEqual(self.cotisation.montant, 100000)
        self.assertEqual(self.cotisation.statut, "attente")

    def test_validation_cotisation(self):
        """Vérifier la validation d'une cotisation"""
        self.cotisation.statut = "confirme"
        self.cotisation.save()
        self.cotisation.refresh_from_db()
        self.assertEqual(self.cotisation.statut, "confirme")


class DonTestCase(TestCase):
    """Tests pour le modèle Don"""

    def setUp(self):
        """Créer un don de test"""
        self.user = User.objects.create_user(
            username="testmembre2",
            password="testpass123"
        )
        self.categorie = Categorie.objects.create(
            nom="Donateurs",
            montant_objectif=0,
            frequence="libre"
        )
        self.membre = Membre.objects.create(
            user=self.user,
            numero_membre="MBR002",
            categorie=self.categorie
        )
        self.don = Don.objects.create(
            membre=self.membre,
            montant=50000,
            description="Don personnel"
        )

    def test_creation_don(self):
        """Vérifier qu'un don peut être créé"""
        self.assertEqual(self.don.montant, 50000)
        self.assertEqual(self.don.description, "Don personnel")

    def test_get_total_dons(self):
        """Vérifier le calcul du total des dons"""
        self.assertEqual(self.membre.get_total_dons(), 50000)


class AuthenticationTestCase(TestCase):
    """Tests pour l'authentification"""

    def setUp(self):
        """Créer des groupes et utilisateurs"""
        self.admin_group = Group.objects.create(name="Administrateurs")
        self.member_group = Group.objects.create(name="Membres")

        self.admin_user = User.objects.create_user(
            username="admin",
            password="admin123"
        )
        self.admin_user.groups.add(self.admin_group)

        self.member_user = User.objects.create_user(
            username="membre",
            password="membre123"
        )
        self.member_user.groups.add(self.member_group)

    def test_admin_authentication(self):
        """Vérifier l'authentification admin"""
        user = User.objects.get(username="admin")
        self.assertTrue(user.groups.filter(name="Administrateurs").exists())

    def test_member_authentication(self):
        """Vérifier l'authentification membre"""
        user = User.objects.get(username="membre")
        self.assertTrue(user.groups.filter(name="Membres").exists())
