from django.template import Library
from utils import functions


register = Library()

@register.filter
def formata_preco(valor):
    return functions.formata_preco(valor)

@register.filter
def cart_total_qtd(carrinho):
    return functions.cart_total_qtd(carrinho)

@register.filter
def cart_totals(carrinho):
    return functions.cart_totals(carrinho)