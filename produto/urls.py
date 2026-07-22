from . import views
from django.urls import path

app_name = 'produto' # Para quando precisarmos chamar a urll lista nos templates, termos
# um namespace chamado produto:lista

urlpatterns = [
    path('', views.ListaProdutos.as_view(), name='lista'),
    path('adicionarcarrinho/', views.AdicionarAoCarrinho.as_view(),
         name='adicionaraocarrinho'),
    path('removerdocarrinho/', views.RemoverDoCarrinho.as_view(),
         name='removerdocarrinho'),
    path('carrinho/', views.Carrinho.as_view(), name='carrinho'),
    path('resumodacompra/', views.ResumoDaCompra.as_view(), name='finalizar'),
    path('<slug>/', views.DetalheProduto.as_view(), name='detalhe'),
]
