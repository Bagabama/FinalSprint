"""Представления приложения pages."""

from django.shortcuts import render


def about(request):
    """Отображает страницу «О проекте»."""
    return render(request, 'pages/about.html')


def rules(request):
    """Отображает страницу «Наши правила»."""
    return render(request, 'pages/rules.html')
