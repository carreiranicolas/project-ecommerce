from django.contrib import admin
from .models import Produto, Variacao


#Irá mostrar as variações em formato de tabela
class VariacaoInline(admin.TabularInline):
    model = Variacao
    extra = 1

#Abaixo, estamos dizendo: No admin do Produto, quero editar as Variacao diretamente 
# ali dentro.
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao_curta', 'get_preco_formatado', 'get_preco_promocional_formatado']
    inlines = [
        VariacaoInline
    ]

# Register your models here.

admin.site.register(Variacao)
admin.site.register(Produto, ProdutoAdmin)