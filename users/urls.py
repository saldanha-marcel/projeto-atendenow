from django.urls import path
from .views import login_view, logout_view
from . import dashboards

urlpatterns = [
    path('', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    path('cliente/', dashboards.client_dashboard, name="client_dashboard"),
    path('agente/', dashboards.agent_dashboard, name="agent_dashboard"),
    path('gestor/', dashboards.manager_dashboard, name="manager_dashboard"),
]
