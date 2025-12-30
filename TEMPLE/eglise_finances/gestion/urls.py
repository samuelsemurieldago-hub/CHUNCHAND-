from django.urls import path
from . import views

app_name = 'gestion'

urlpatterns = [
    # Authentification
    path('', views.login_view, name='login'),
    path('login/', views.login_view, name='login_alt'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboards
    path('dashboard/', views.dashboard, name='dashboard'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('member/dashboard/', views.member_dashboard, name='member_dashboard'),
    
    # Gestion membres
    path('admin/membres/', views.liste_membres, name='liste_membres'),
    path('admin/membres/<int:pk>/', views.detail_membre, name='detail_membre'),
    
    # Cotisations
    path('admin/membres/<int:membre_id>/cotisation/creer/', views.creer_cotisation, name='creer_cotisation'),
    path('admin/cotisation/<int:pk>/valider/', views.valider_cotisation, name='valider_cotisation'),
    
    # Dons
    path('admin/membres/<int:membre_id>/don/creer/', views.creer_don, name='creer_don'),
    
    # PDF
    path('pdf/', views.generer_pdf, name='generer_pdf'),
    path('admin/membres/<int:membre_id>/pdf/', views.generer_pdf, name='generer_pdf_admin'),
    
    # Export
    path('admin/export/excel/', views.export_excel, name='export_excel'),
]
