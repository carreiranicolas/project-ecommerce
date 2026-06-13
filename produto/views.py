from django.shortcuts import render
from django.views.generic.list import ListView
from django.views import View
from django.http import HttpResponse #Usado para testar quando chamamos a url se está
#batendo na view certinho:

# def get(self, *args, **kwargs):
#         return HttpResponse('nome da view')


from . import models


# Create your views here.

#Criando nossas views usando CBV

class ListaProdutos(ListView): 
    model = models.Produto
    template_name = 'produto/lista.html'

    context_object_name = 'produtos'



class DetalheProduto(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Detalhe Produto')


class AdicionarAoCarrinho(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Adicionar Carrinho')


class RemoverDoCarrinho(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Remover Carrinho')



class Carrinho(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Carrinho')


class Finalizar(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Finalizar')




