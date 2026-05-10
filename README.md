# Кейс-задача №3 — Веб-приложение «Приветствие» на Django

Простое веб-приложение, где пользователь вводит своё имя на главной
странице, а после отправки формы получает персонализированное
приветствие. Имена сохраняются в базе данных SQLite.

## Реализованный функционал

- Главная страница с формой ввода имени и кнопкой `Submit`.
- Модель `UserName` с единственным полем `name`.
- View, сохраняющее имя в БД и показывающее приветствие.
- Обработка пустого поля имени.
- CSS-стилизация (градиент, скруглённые поля и кнопки, тени).
- Защита от **CSRF**: `CsrfViewMiddleware` + `{% csrf_token %}` в шаблоне.

## Запуск

```bash
python -m venv venv
source venv/bin/activate         # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations greetings
python manage.py migrate
python manage.py runserver
```

Открыть в браузере: http://127.0.0.1:8000/
