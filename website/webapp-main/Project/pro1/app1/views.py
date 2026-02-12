from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.conf import settings
from .models import Users
from .forms import CP
import requests
import random


# =========================
# Home
# =========================
def home(request):
    return render(request, "Home.html")


# =========================
# Register
# =========================
def register(request):
    if request.method != "POST":
        return render(request, "Register.html")

    name = request.POST.get("na")
    email = request.POST.get("ew")
    password = request.POST.get("pq")
    confirm_password = request.POST.get("pq1")
    image = request.FILES.get("photo")
    captcha = request.POST.get("g-recaptcha-response")

    if password != confirm_password:
        return render(request, "Register.html", {"Err": "Passwords do not match!"})

    if Users.objects.filter(Email=email).exists():
        return render(request, "Register.html", {"Err": "Email already exists!"})

    # Verify reCAPTCHA
    verify_url = "https://www.google.com/recaptcha/api/siteverify"
    payload = {
        "secret": "6LcYdlIsAAAAAM5OO8sffhbUIGE1QfVsZuxIoyYC",
        "response": captcha,
    }

    response = requests.post(verify_url, data=payload)
    result = response.json()

    if not result.get("success"):
        return render(request, "Register.html", {"Err": "Invalid Captcha!"})

    # Create Custom User
    user_obj = Users.objects.create(
        Name=name,
        Email=email,
        Password=make_password(password),
        Image=image,
    )

    # Create Django Auth User
    User.objects.create_user(username=email, password=password)

    return redirect("Login")


# =========================
# Login
# =========================
def login_view(request):
    form = CP(request.POST or None)

    if request.method != "POST":
        return render(request, "Login.html", {"x": form})

    email = request.POST.get("em")
    password = reque
