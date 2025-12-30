from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User, Group
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.db.models import Sum, Q, F, Count
from django.db import models
from django.utils import timezone
from django.http import HttpResponse, JsonResponse
from django.template.loader import render_to_string
from django.conf import settings

from datetime import datetime, timedelta
from decimal import Decimal
import json

from .models import (
    Categorie, Membre, Cotisation, Don
)
from .forms import (
    LoginForm, CotisationForm, DonForm,
    MembreForm, CategorieForm
)

# ============================================================================
# AUTHENTIFICATION
# ============================================================================

@require_http_methods(["GET", "POST"])
def login_view(request):
    """Vue de connexion pour admin et membres"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        role = request.POST.get('role', 'admin')  # 'admin' ou 'member'
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Vérifier que l'utilisateur a le bon rôle
            if role == 'admin' and not user.groups.filter(name='Administrateurs').exists():
                messages.error(request, 'Accès administrateur refusé.')
                return redirect('login')
            elif role == 'member' and not user.groups.filter(name='Membres').exists():
                messages.error(request, 'Accès membre refusé.')
                return redirect('login')
            
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Identifiant ou mot de passe incorrect.')
    
    return render(request, 'gestion/login.html')


@login_required
def logout_view(request):
    """Déconnexion"""
    logout(request)
    messages.success(request, 'Vous avez été déconnecté.')
    return redirect('login')


# ============================================================================
# VÉRIFICATION DE RÔLES
# ============================================================================

def is_admin(user):
    """Vérifier si l'utilisateur est administrateur"""
    return user.groups.filter(name='Administrateurs').exists()


def is_member(user):
    """Vérifier si l'utilisateur est membre"""
    return user.groups.filter(name='Membres').exists()


# ============================================================================
# DASHBOARDS
# ============================================================================

@login_required
def dashboard(request):
    """Dashboard principal - redirige selon le rôle"""
    if is_admin(request.user):
        return redirect('admin_dashboard')
    elif is_member(request.user):
        return redirect('member_dashboard')
    else:
        messages.error(request, 'Rôle non défini.')
        return redirect('logout')


@login_required
def admin_dashboard(request):
    """Dashboard administrateur"""
    if not is_admin(request.user):
        messages.error(request, 'Accès non autorisé.')
        return redirect('dashboard')
    
    # Statistiques globales
    total_membres = Membre.objects.count()
    total_categories = Categorie.objects.count()
    
    # Calculs financiers
    total_cotise = Cotisation.objects.filter(statut='confirme').aggregate(
        total=Sum('montant')
    )['total'] or 0
    
    total_dons = Don.objects.aggregate(total=Sum('montant'))['total'] or 0
    
    total_recettes = total_cotise + total_dons
    
    # Cotisations en attente
    cotisations_attente = Cotisation.objects.filter(statut='attente').count()
    
    # Top contributeurs
    top_contributeurs = Membre.objects.annotate(
        total_cotise=Sum('cotisation__montant', filter=Q(cotisation__statut='confirme')),
        total_dons=Sum('don__montant'),
    ).annotate(
        total_verse=F('total_cotise') + F('total_dons')
    ).order_by('-total_verse')[:10]
    
    # Recettes par mois (12 derniers mois)
    today = timezone.now().date()
    recettes_par_mois = []
    
    for i in range(11, -1, -1):
        date = today - timedelta(days=30*i)
        month_start = date.replace(day=1)
        if i > 0:
            month_end = (date.replace(day=1) - timedelta(days=1)).replace(day=1) + timedelta(days=32)
        else:
            month_end = today
        
        cotisations = Cotisation.objects.filter(
            statut='confirme',
            date_paiement__gte=month_start,
            date_paiement__lt=month_end
        ).aggregate(total=Sum('montant'))['total'] or 0
        
        dons = Don.objects.filter(
            date_paiement__gte=month_start,
            date_paiement__lt=month_end
        ).aggregate(total=Sum('montant'))['total'] or 0
        
        recettes_par_mois.append({
            'mois': date.strftime('%b %Y'),
            'montant': float(cotisations + dons)
        })
    
    # Répartition par catégorie
    repartition_categories = Categorie.objects.annotate(
        nb_membres=models.Count('membre'),
        total_cotise=Sum('membre__cotisation__montant', 
                        filter=Q(membre__cotisation__statut='confirme'))
    ).values('nom', 'nb_membres', 'total_cotise')
    
    # Alertes
    alertes = []
    
    # Membres sans paiement depuis 6 mois
    six_months_ago = today - timedelta(days=180)
    membres_inactifs = Membre.objects.exclude(
        cotisation__date_paiement__gte=six_months_ago
    ).exclude(
        don__date_paiement__gte=six_months_ago
    ).distinct()
    if membres_inactifs.count() > 0:
        alertes.append({
            'type': 'warning',
            'message': f'{membres_inactifs.count()} membre(s) n\'ont pas payé depuis 6 mois'
        })
    
    context = {
        'total_membres': total_membres,
        'total_categories': total_categories,
        'total_cotise': total_cotise,
        'total_dons': total_dons,
        'total_recettes': total_recettes,
        'cotisations_attente': cotisations_attente,
        'top_contributeurs': top_contributeurs,
        'recettes_par_mois': json.dumps(recettes_par_mois),
        'repartition_categories': repartition_categories,
        'alertes': alertes,
    }
    
    return render(request, 'gestion/admin/dashboard.html', context)


@login_required
def member_dashboard(request):
    """Dashboard personnel du membre"""
    if not is_member(request.user):
        messages.error(request, 'Accès non autorisé.')
        return redirect('dashboard')
    
    try:
        membre = request.user.membre
    except Membre.DoesNotExist:
        messages.error(request, 'Profil membre non trouvé.')
        return redirect('logout')
    
    # Statistiques personnelles
    total_cotise = membre.get_total_cotise()
    total_dons = membre.get_total_dons()
    total_verse = membre.get_total_verse()
    solde_cotisation = membre.get_solde_cotisation()
    pourcentage = membre.get_pourcentage_progression()
    
    # Historique des transactions (20 dernières)
    cotisations = Cotisation.objects.filter(membre=membre).order_by('-date_paiement')[:20]
    dons = Don.objects.filter(membre=membre).order_by('-date_paiement')[:20]
    
    context = {
        'membre': membre,
        'total_cotise': total_cotise,
        'total_dons': total_dons,
        'total_verse': total_verse,
        'solde_cotisation': solde_cotisation,
        'pourcentage': pourcentage,
        'cotisations': cotisations,
        'dons': dons,
    }
    
    return render(request, 'gestion/member/dashboard.html', context)


# ============================================================================
# GESTION DES MEMBRES (ADMIN)
# ============================================================================

@login_required
def liste_membres(request):
    """Liste des membres avec filtrage et recherche"""
    if not is_admin(request.user):
        messages.error(request, 'Accès non autorisé.')
        return redirect('dashboard')
    
    membres = Membre.objects.select_related('categorie', 'user').all()
    
    # Recherche
    q = request.GET.get('q', '')
    if q:
        membres = membres.filter(
            Q(user__first_name__icontains=q) |
            Q(user__last_name__icontains=q) |
            Q(numero_membre__icontains=q) |
            Q(user__username__icontains=q)
        )
    
    # Filtrage par catégorie
    categorie_id = request.GET.get('categorie', '')
    if categorie_id:
        membres = membres.filter(categorie_id=categorie_id)
    
    # Filtrage par statut
    statut = request.GET.get('statut', '')
    if statut == 'actif':
        membres = membres.filter(is_actif=True)
    elif statut == 'inactif':
        membres = membres.filter(is_actif=False)
    
    # Tri
    tri = request.GET.get('tri', 'nom')
    if tri == 'nom':
        membres = membres.order_by('user__last_name', 'user__first_name')
    elif tri == 'progression':
        # Tri par progression (nécessite une annotation)
        from django.db.models import Sum
        membres = membres.annotate(
            total_cotise=Sum('cotisation__montant', filter=Q(cotisation__statut='confirme'))
        ).order_by('-total_cotise')
    
    categories = Categorie.objects.all()
    
    context = {
        'membres': membres,
        'categories': categories,
        'q': q,
        'categorie_id': categorie_id,
        'statut': statut,
        'tri': tri,
    }
    
    return render(request, 'gestion/admin/liste_membres.html', context)


@login_required
def detail_membre(request, pk):
    """Détail d'un membre"""
    if not is_admin(request.user):
        messages.error(request, 'Accès non autorisé.')
        return redirect('dashboard')
    
    membre = get_object_or_404(Membre, pk=pk)
    
    # Transactions
    cotisations = Cotisation.objects.filter(membre=membre).order_by('-date_paiement')
    dons = Don.objects.filter(membre=membre).order_by('-date_paiement')
    emprunts = Emprunt.objects.filter(membre=membre).order_by('-date_emprunt')
    remboursements = Remboursement.objects.filter(emprunt__membre=membre).order_by('-date_remboursement')
    
    # Statistiques
    total_cotise = membre.get_total_cotise()
    solde = membre.get_solde_cotisation()
    
    context = {
        'membre': membre,
        'cotisations': cotisations,
        'dons': dons,
        'emprunts': emprunts,
        'remboursements': remboursements,
        'total_cotise': total_cotise,
        'solde': solde,
    }
    
    return render(request, 'gestion/admin/detail_membre.html', context)


# ============================================================================
# GESTION DES COTISATIONS (ADMIN)
# ============================================================================

@login_required
def creer_cotisation(request, membre_id):
    """Créer une cotisation"""
    if not is_admin(request.user):
        messages.error(request, 'Accès non autorisé.')
        return redirect('dashboard')
    
    membre = get_object_or_404(Membre, pk=membre_id)
    
    if request.method == 'POST':
        form = CotisationForm(request.POST)
        if form.is_valid():
            cotisation = form.save(commit=False)
            cotisation.membre = membre
            cotisation.save()
            messages.success(request, 'Cotisation créée avec succès.')
            return redirect('detail_membre', pk=membre_id)
    else:
        form = CotisationForm()
    
    context = {
        'form': form,
        'membre': membre,
    }
    
    return render(request, 'gestion/admin/form_cotisation.html', context)


@login_required
def valider_cotisation(request, pk):
    """Valider une cotisation"""
    if not is_admin(request.user):
        messages.error(request, 'Accès non autorisé.')
        return redirect('dashboard')
    
    cotisation = get_object_or_404(Cotisation, pk=pk)
    
    if cotisation.statut != 'attente':
        messages.error(request, 'Cette cotisation a déjà été traitée.')
        return redirect('detail_membre', pk=cotisation.membre.pk)
    
    cotisation.statut = 'confirme'
    cotisation.save()
    messages.success(request, 'Cotisation validée.')
    return redirect('detail_membre', pk=cotisation.membre.pk)


# ============================================================================
# AUTRES OPÉRATIONS FINANCIÈRES
# ============================================================================

@login_required
def creer_don(request, membre_id):
    """Créer un don"""
    if not is_admin(request.user):
        messages.error(request, 'Accès non autorisé.')
        return redirect('dashboard')
    
    membre = get_object_or_404(Membre, pk=membre_id)
    
    if request.method == 'POST':
        form = DonForm(request.POST)
        if form.is_valid():
            don = form.save(commit=False)
            don.membre = membre
            don.save()
            messages.success(request, 'Don enregistré avec succès.')
            return redirect('detail_membre', pk=membre_id)
    else:
        form = DonForm()
    
    context = {'form': form, 'membre': membre}
    return render(request, 'gestion/admin/form_don.html', context)


# ============================================================================
# GÉNÉRATION PDF
# ============================================================================

@login_required
def generer_pdf(request, membre_id=None):
    """Générer PDF récapitulatif"""
    if is_member(request.user):
        # Membre ne peut télécharger que son propre PDF
        if membre_id is None:
            membre = request.user.membre
        else:
            messages.error(request, 'Accès non autorisé.')
            return redirect('member_dashboard')
    elif is_admin(request.user):
        # Admin peut télécharger n'importe quel PDF
        if membre_id is None:
            messages.error(request, 'ID membre requis.')
            return redirect('admin_dashboard')
        membre = get_object_or_404(Membre, pk=membre_id)
    else:
        messages.error(request, 'Accès non autorisé.')
        return redirect('login')
    
    # Générer HTML pour le PDF
    html_string = render_to_string('gestion/pdf_template.html', {
        'membre': membre,
        'total_cotise': membre.get_total_cotise(),
        'total_dons': membre.get_total_dons(),
        'solde_cotisation': membre.get_solde_cotisation(),
        'pourcentage': membre.get_pourcentage_progression(),
        'cotisations': Cotisation.objects.filter(membre=membre),
        'dons': Don.objects.filter(membre=membre),
    })
    
    try:
        from weasyprint import HTML, CSS
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="Recapitulatif_{membre.numero_membre}.pdf"'
        
        HTML(string=html_string).write_pdf(response)
        return response
    except ImportError:
        messages.error(request, 'WeasyPrint non installé. Veuillez l\'installer.')
        return redirect('detail_membre', pk=membre.pk)


# ============================================================================
# EXPORTS
# ============================================================================

@login_required
def export_excel(request):
    """Exporter les données en Excel"""
    if not is_admin(request.user):
        messages.error(request, 'Accès non autorisé.')
        return redirect('dashboard')
    
    try:
        import openpyxl
        from openpyxl.styles import Font, PatternFill
        
        # Créer un classeur
        wb = openpyxl.Workbook()
        
        # Feuille 1: Membres
        ws = wb.active
        ws.title = "Membres"
        ws.append(['Numéro', 'Nom', 'Catégorie', 'Total Cotisé', 'Solde', 'Progression %'])
        
        for membre in Membre.objects.all():
            ws.append([
                membre.numero_membre,
                membre.user.get_full_name(),
                membre.categorie.nom,
                float(membre.get_total_cotise()),
                float(membre.get_solde_cotisation()),
                round(membre.get_pourcentage_progression(), 2),
            ])
        
        # Feuille 2: Cotisations
        ws2 = wb.create_sheet("Cotisations")
        ws2.append(['Membre', 'Montant', 'Date', 'Statut'])
        for cot in Cotisation.objects.all():
            ws2.append([
                cot.membre.numero_membre,
                float(cot.montant),
                str(cot.date_paiement),
                cot.statut,
            ])
        
        # Réponse
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename="Export_Finances.xlsx"'
        wb.save(response)
        return response
    except ImportError:
        messages.error(request, 'openpyxl non installé.')
        return redirect('admin_dashboard')
