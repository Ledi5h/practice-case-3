"""Модели приложения greetings."""
from django.db import models


class UserName(models.Model):
    """Простая модель для хранения введённых пользователями имён."""

    name = models.CharField(max_length=100, verbose_name="Имя пользователя")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Имя пользователя"
        verbose_name_plural = "Имена пользователей"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.name
