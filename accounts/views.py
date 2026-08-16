from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.shortcuts import render
from django.shortcuts import render
from django.contrib.auth import authenticate , login ,logout
from django.contrib.auth.decorators import login_required




def home(request):
    return render(request, "accounts/home.html")

def login_page(request):
    error = None
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
             error = "Invalid username or password."

    return render(request, "accounts/login.html", {"error": error})




def register_page(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = User.objects.create_user(
            username=username,
            password=password
        )

        print(user)

    return render(request, "accounts/register.html")


@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")


def logout_page(request):
    logout(request)
    return redirect("login")