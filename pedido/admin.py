from django.contrib import admin
from .models import Pedido, ItemPedido

#Fazendo o InLIne abaixo para quando visualizarmos um pedido, ja visualizarmos
# todos seus itens

class ItemPedidoInLine(admin.TabularInline):
    model = ItemPedido
    extra = 1


class PedidoAdmin(admin.ModelAdmin):
    inlines = [
        ItemPedidoInLine
    ]


# Register your models here.

admin.site.register(Pedido, PedidoAdmin)
admin.site.register(ItemPedido)
