# Проект «Моя компания» — ТехноСфера (Django)

Веб-приложение на Django с двумя приложениями (`core`, `services`), сложными контекстными словарями с коллекциями пользовательских классов, кастомными шаблонными фильтрами, наследованием блоков от `base.html`, моделями БД и миграциями.

## Основные компоненты

- `core/entities.py` — пользовательские классы (`Office`, `NewsArticle`, `Person`, `Department`, `Milestone`, `CompanyValue`, `PartnerCompany`, `ServicePackage`) и коллекции объектов.
- `core/context_processors.py` — глобальный контекст компании для `base.html` и дочерних страниц.
- `core/templatetags/company_filters.py` — кастомные фильтры (`format_euro`, `ru_years`, `phone_href`, `read_time`).
- `templates/base.html` — родительский шаблон с наследуемым блоком `company_banner` (`{{ block.super }}` в дочерних шаблонах).
- `services/models.py` — 5 моделей сущностей для финального проекта (`Department`, `OfficeLocation`, `ServiceSolution`, `NewsPost`, `ClientInquiry`), по 6 полей в каждой.
- `services/migrations/0001_initial.py` — начальная миграция (применена, таблицы БД пусты).

## Запуск

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Открыть в браузере: `http://127.0.0.1:8000/`
