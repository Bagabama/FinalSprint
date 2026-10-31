"""Конфигурация приложения pages."""

from django.apps import AppConfig


class PagesConfig(AppConfig):
    """Настройки приложения статичных страниц."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'pages'
    verbose_name = 'Страницы'
