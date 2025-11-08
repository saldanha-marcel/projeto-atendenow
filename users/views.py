from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            role = user.profile.role

            if role == "client":
                return redirect("client_dashboard")
            elif role == "agent":
                return redirect("agent_dashboard")
            elif role == "manager":
                return redirect("manager_dashboard")
            else:
                return redirect("admin:index")

        messages.error(request, "Usuário ou senha incorretos")

    return render(request, "users/login.html")

def logout_view(request):
    logout(request)
    return redirect("login")
