from django.urls import path
from . import views

urlpatterns = [
    # Exemplo de rota temporária só para testar
    path('', views.ticket_list, name='ticket_list'),
]
