from django.contrib import admin
from .models import Categorie, Membre, Cotisation, Don


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'montant_objectif', 'frequence']
    list_filter = ['frequence']
    search_fields = ['nom']
    ordering = ['-montant_objectif']


@admin.register(Membre)
class MembreAdmin(admin.ModelAdmin):
    list_display = ['numero_membre', 'get_full_name', 'categorie', 'is_actif', 'date_inscription']
    list_filter = ['categorie', 'is_actif', 'date_inscription']
    search_fields = ['numero_membre', 'user__first_name', 'user__last_name', 'user__username']
    ordering = ['user__last_name', 'user__first_name']
    
    def get_full_name(self, obj):
        return obj.user.get_full_name()
    get_full_name.short_description = 'Nom complet'


@admin.register(Cotisation)
class CotisationAdmin(admin.ModelAdmin):
    list_display = ['get_membre', 'montant', 'date_paiement', 'statut']
    list_filter = ['statut', 'date_paiement', 'membre__categorie']
    search_fields = ['membre__numero_membre', 'membre__user__first_name', 'membre__user__last_name']
    ordering = ['-date_paiement']
    actions = ['mark_as_confirmed']
    
    def get_membre(self, obj):
        return obj.membre.numero_membre
    get_membre.short_description = 'Membre'
    
    def mark_as_confirmed(self, request, queryset):
        updated = queryset.update(statut='confirme')
        self.message_user(request, f'{updated} cotisation(s) validée(s).')
    mark_as_confirmed.short_description = 'Valider les cotisations sélectionnées'


@admin.register(Don)
class DonAdmin(admin.ModelAdmin):
    list_display = ['get_membre', 'montant', 'date_paiement', 'description']
    list_filter = ['date_paiement', 'membre__categorie']
    search_fields = ['membre__numero_membre', 'description']
    ordering = ['-date_paiement']
    
    def get_membre(self, obj):
        return obj.membre.numero_membre
    get_membre.short_description = 'Membre'

