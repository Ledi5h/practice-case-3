"""Формы приложения greetings."""
from django import forms
from .models import UserName


class UserNameForm(forms.ModelForm):
    """Форма ввода имени."""

    class Meta:
        model = UserName
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Введите ваше имя",
                "autocomplete": "off",
            }),
        }
        labels = {"name": "Имя"}
        error_messages = {
            "name": {
                "required": "Поле имени не может быть пустым.",
                "max_length": "Имя слишком длинное (максимум 100 символов).",
            }
        }

    def clean_name(self):
        """Дополнительная валидация: убираем пробелы и проверяем,
        что строка не пуста после strip()."""
        name = self.cleaned_data.get("name", "").strip()
        if not name:
            raise forms.ValidationError("Поле имени не может быть пустым.")
        return name
