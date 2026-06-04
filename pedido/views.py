from django.shortcuts import render
from django.views import View
from django.views.generic import ListView
from django.http import HttpResponse #Usado para testar quando chamamos a url se está
#batendo na view certinho:

# def get(self, *args, **kwargs):
#         return HttpResponse('nome da view')


# Create your views here.

class Pagar(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Pagar')

class FecharPedido(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Fechar Pedido')    

class Detalhe(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Detalhe')
