from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages

from .forms import RegisterForm

def register_view(request):

    if request.method == "POST":

        form = RegisterForm(request.POST, request.FILES)

        print(form.is_valid())
        print(form.errors)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect("/dashboard/")

    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")

        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("/dashboard/")

        messages.error(
            request,
            "Invalid username or password."
        )

    return render(
        request,
        "accounts/login.html"
    )


def logout_view(request):

    logout(request)

    return redirect("/")