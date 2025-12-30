from django import forms
from django.contrib.auth.models import User
from .models import Categorie, Membre, Cotisation, Don


class LoginForm(forms.Form):
    """Formulaire de connexion"""
    ROLE_CHOICES = [
        ('admin', 'Administrateur'),
        ('member', 'Membre'),
    ]
    
    username = forms.CharField(
        label='Identifiant',
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Votre identifiant'
        })
    )
    password = forms.CharField(
        label='Mot de passe',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Votre mot de passe'
        })
    )
    role = forms.ChoiceField(
        label='Rôle',
        choices=ROLE_CHOICES,
        widget=forms.RadioSelect(attrs={
            'class': 'form-check-input'
        })
    )


class MembreForm(forms.ModelForm):
    """Formulaire pour créer/éditer un membre"""
    class Meta:
        model = Membre
        fields = ['categorie', 'numero_membre', 'telephone', 'adresse', 'is_actif', 'notes']
        widgets = {
            'categorie': forms.Select(attrs={'class': 'form-control'}),
            'numero_membre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Numéro du membre'
            }),
            'telephone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+243...'
            }),
            'adresse': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
            'is_actif': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2
            }),
        }


class CategorieForm(forms.ModelForm):
    """Formulaire pour créer/éditer une catégorie"""
    class Meta:
        model = Categorie
        fields = ['nom', 'montant_objectif', 'frequence', 'description']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom de la catégorie'
            }),
            'montant_objectif': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '500000'
            }),
            'frequence': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
        }


class CotisationForm(forms.ModelForm):
    """Formulaire pour créer/éditer une cotisation"""
    class Meta:
        model = Cotisation
        fields = ['montant', 'date_paiement', 'reference_transaction', 'notes']
        widgets = {
            'montant': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00'
            }),
            'date_paiement': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'reference_transaction': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Référence (optionnelle)'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2
            }),
        }


class DonForm(forms.ModelForm):
    """Formulaire pour créer un don"""
    class Meta:
        model = Don
        fields = ['montant', 'date_paiement', 'description', 'reference_transaction', 'notes']
        widgets = {
            'montant': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00'
            }),
            'date_paiement': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Description du don'
            }),
            'reference_transaction': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Référence (optionnelle)'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2
            }),
        }

