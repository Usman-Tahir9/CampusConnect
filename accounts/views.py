from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm

from .forms import StudentRegistrationForm


def register(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            messages.success(
                request,
                "Your account has been created successfully. Please log in."
            )

            return redirect("login")

    else:
        form = StudentRegistrationForm()

    return render(request, "accounts/register.html", {
        "form": form
    })


def user_login(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(
                request,
                f"Welcome back, {user.first_name or user.username}!"
            )

            return redirect("home")

    else:
        form = AuthenticationForm()

    return render(request, "accounts/login.html", {
        "form": form
    })


def user_logout(request):

    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been logged out successfully.")

    return redirect("home")
