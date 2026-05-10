"""Представления приложения greetings."""
from django.shortcuts import render, redirect
from .forms import UserNameForm


def index(request):
    """Главная страница: форма ввода имени и приветствие."""
    greeting = None

    if request.method == "POST":
        form = UserNameForm(request.POST)
        if form.is_valid():
            user_name = form.save()
            return redirect(f"{request.path}?greeted={user_name.name}")
    else:
        form = UserNameForm()
        greeted = request.GET.get("greeted")
        if greeted:
            greeting = greeted

    context = {"form": form, "greeting": greeting}
    return render(request, "greetings/index.html", context)
