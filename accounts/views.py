from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.shortcuts import render
from django.shortcuts import render
from django.contrib.auth import authenticate , login ,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.tokens import default_token_generator
from django.urls import reverse
from django.core.mail import send_mail



def home(request):
    return render(request, "accounts/home.html")




 #Im going to use inbuilt user authentication system.so i use email field as username field in authentication process

def login_page(request):
    error = None
    if request.method == "POST":
        username = request.POST["email"]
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
        email = request.POST["email"]
        password = request.POST["password"]

        user = User.objects.create_user(
            username=email,
            password=password,
            email=email
        )

        user.is_active = False
        user.save()


        token = default_token_generator.make_token(user)
        verification_url = request.build_absolute_uri(
            reverse("verify_email", args=[user.id, token])
        )

        send_mail(
            "Verify your email",
             f"Click this link to verify your account:\n\n{verification_url}",
            "masterisira591@gmail.com",
            [email],
)
        

        print(user)

    return render(request, "accounts/register.html")


@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")


def logout_page(request):
    logout(request)
    return redirect("login")


def verify_email(request, user_id, token):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return render(request, "accounts/verification_failed.html")

    if default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()

        return redirect("login")

    return render(request, "accounts/verification_failed.html")