# Компания «ТехноСфера» (Django)

Веб-приложение с разделами компании и обработкой любых подпутей (catch-all).

## Структура маршрутов

- `/` — Главная страница
- `/about/` — О компании (включая любые подпути: `/about/history`, `/about/team/2020` и др.)
- `/news/` — Новости (включая любые подпути: `/news/yellowsubmarine`, `/news/2026`, `/news/12345` и др.)
- `/management/` — Руководство компании (включая любые подпути: `/management/director`, `/management/ceo/bio` и др.)
- `/contacts/` или `/contact/` — Контактная информация (включая любые подпути: `/contacts/map`, `/contact/us`, `/contacts/odesa/tairovo` и др.)

## Запуск проекта

1. Установка зависимостей:
```bash
pip install -r requirements.txt
```

2. Запуск сервера:
```bash
python manage.py runserver
```

3. Открыть в браузере:
```
http://127.0.0.1:8000/
```
