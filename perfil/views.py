from django.shortcuts import render
from django.views.generic import ListView
from django.views import View
from django.http import HttpResponse #Usado para testar quando chamamos a url se está
#batendo na view certinho:

# def get(self, *args, **kwargs):
#         return HttpResponse('nome da view')

# Create your views here.


class Criar(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Criar')

class Atualizar(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Atualizar')


class Login(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Login')


class Logout(View):
    def get(self, *args, **kwargs):
        return HttpResponse('Logout')



