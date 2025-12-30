from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.utils import timezone

class Categorie(models.Model):
    """Catégories de membres avec montants et fréquences"""
    FREQUENCE_CHOICES = [
        ('2ans', '2 ans'),
        ('aucune', 'Pas d\'obligation'),
        ('libre', 'Libre'),
    ]
    
    nom = models.CharField(max_length=100, unique=True)
    montant_objectif = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Montant objectif en FCFA"
    )
    frequence = models.CharField(max_length=20, choices=FREQUENCE_CHOICES)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-montant_objectif']
        verbose_name_plural = 'Catégories'
    
    def __str__(self):
        return f"{self.nom} ({self.montant_objectif:,.0f} FCFA)"


class Membre(models.Model):
    """Profil des membres de l'église"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='membre')
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT)
    numero_membre = models.CharField(max_length=50, unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    adresse = models.TextField(blank=True)
    date_inscription = models.DateTimeField(auto_now_add=True)
    is_actif = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['user__last_name', 'user__first_name']
    
    def __str__(self):
        return f"{self.user.get_full_name()} ({self.numero_membre})"
    
    def get_total_cotise(self):
        """Total des cotisations payées"""
        return self.cotisation_set.filter(statut='confirme').aggregate(
            total=models.Sum('montant')
        )['total'] or 0
    
    def get_total_dons(self):
        """Total des dons"""
        return self.don_set.aggregate(total=models.Sum('montant'))['total'] or 0
    
    def get_solde_cotisation(self):
        """Montant restant à cotiser"""
        objectif = self.categorie.montant_objectif
        total_cotise = self.get_total_cotise()
        return max(0, objectif - total_cotise)
    
    def get_pourcentage_progression(self):
        """Pourcentage de progression de la cotisation"""
        objectif = self.categorie.montant_objectif
        if objectif == 0:
            return 0
        total_cotise = self.get_total_cotise()
        return min(100, (total_cotise / objectif) * 100)
    
    def get_total_verse(self):
        """Total versé = cotisations uniquement"""
        return self.get_total_cotise()


class Cotisation(models.Model):
    """Paiements de cotisation"""
    STATUT_CHOICES = [
        ('attente', 'En attente'),
        ('confirme', 'Confirmé'),
        ('refuse', 'Refusé'),
    ]
    
    membre = models.ForeignKey(Membre, on_delete=models.CASCADE)
    montant = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    date_paiement = models.DateField(default=timezone.now)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='attente')
    reference_transaction = models.CharField(max_length=100, blank=True, unique=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_paiement']
    
    def __str__(self):
        return f"Cotisation {self.membre.numero_membre} - {self.montant:,.0f} FCFA ({self.statut})"


class Don(models.Model):
    """Paiements de dons"""
    membre = models.ForeignKey(Membre, on_delete=models.CASCADE)
    montant = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    date_paiement = models.DateField(default=timezone.now)
    description = models.CharField(max_length=200, blank=True)
    reference_transaction = models.CharField(max_length=100, blank=True, unique=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date_paiement']
    
    def __str__(self):
        return f"Don {self.membre.numero_membre} - {self.montant:,.0f} FCFA"



