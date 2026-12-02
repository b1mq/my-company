# Проект «Моя компания» — ТехноСфера (Django)

Многораздельное веб-приложение на Django с отдельным приложением услуг, подразделами, статическими ресурсами (CSS и SVG-иллюстрации), умными переадресациями и кастомной страницей 404.

## Приложения в проекте

- `core` — основной модуль компании (Главная, О компании, Новости, Руководство, Контакты, 404 и редиректы).
- `services` — отдельный Django-модуль услуг и технологических решений (`/services/`).

## Разделы и подразделы (6 разделов, 18 подразделов)

1. **Главная** (`/`)
2. **О компании** (`/about/`): `/about/history/`, `/about/team/`, `/about/mission/`, `/about/partners/`
3. **Услуги и решения** (`/services/`): `/services/cloud/`, `/services/development/`, `/services/security/`, `/services/ai/`
4. **Новости** (`/news/`): `/news/tech/`, `/news/events/`, `/news/releases/`
5. **Руководство** (`/management/`): `/management/board/`, `/management/executives/`, `/management/advisors/`
6. **Контакты** (`/contacts/`): `/contacts/france/`, `/contacts/ukraine/`, `/contacts/austria/`, `/contacts/germany/`

## Обработка неверных адресов и редиректы

- Альтернативные пути (`/home/`, `/company/`, `/team/`, `/products/`, `/contact/`, `/contact/<country>/`) перенаправляются (`302`) на актуальные разделы.
- Неизвестные подпути внутри существующих разделов перенаправляются на базовую страницу своего раздела.
- Несуществующие корневые разделы отдают кастомную страницу **404** (`templates/404.html`).

## Запуск

```bash
pip install -r requirements.txt
python manage.py runserver
```

Открыть в браузере: `http://127.0.0.1:8000/`
