from . import views
from django.urls import path

app_name = 'pedido'

urlpatterns = [
    path('', views.Pagar.as_view(), name='pagar'),
    path('salvarpedido/', views.SalvarPedido.as_view(), name='fecharpedido'),
    path('detalhe/', views.Detalhe.as_view(), name='detalhe')
]
