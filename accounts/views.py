from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, "accounts/home.html")


def login_page(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            error = "Invalid username or password."

    return render(request, "accounts/login.html", {"error": error})


def register_page(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            error = "All fields are required."
        elif User.objects.filter(username=username).exists():
            error = "Username already exists."
        else:
            User.objects.create_user(username=username, password=password)
            return redirect("login")

    return render(request, "accounts/register.html", {"error": error})


@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")


def logout_page(request):
    logout(request)
    return redirect("login")