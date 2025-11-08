from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def client_dashboard(request):
    return render(request, "users/dashboards/client.html")

@login_required
def agent_dashboard(request):
    return render(request, "users/dashboards/agent.html")

@login_required
def manager_dashboard(request):
    return render(request, "users/dashboards/manager.html")
