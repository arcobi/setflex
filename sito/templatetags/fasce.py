from sito.models import *
from django import template



register = template.Library()

@register.simple_tag
def fascia(format_string):
    return Fascia.objects.all()

register.filter('fascia_list', fascia)
