from django.template import Library
from utils import functions


register = Library()

@register.filter
def formata_preco(valor):
    return functions.formata_preco(valor)