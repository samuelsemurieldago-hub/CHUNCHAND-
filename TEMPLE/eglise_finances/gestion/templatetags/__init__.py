from django import template
from django.contrib.auth.models import Group

register = template.Library()


@register.filter
def is_admin(user):
    """Vérifier si l'utilisateur est administrateur"""
    return user.groups.filter(name='Administrateurs').exists()


@register.filter
def is_member(user):
    """Vérifier si l'utilisateur est membre"""
    return user.groups.filter(name='Membres').exists()


@register.filter
def format_currency(value):
    """Formater une valeur en devise"""
    try:
        return f"{float(value):,.0f} FCFA"
    except (ValueError, TypeError):
        return value
