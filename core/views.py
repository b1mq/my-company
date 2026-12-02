from django.shortcuts import render, redirect
from .entities import (
    OFFICES,
    NEWS_ARTICLES,
    PEOPLE,
    DEPARTMENTS,
    MILESTONES,
    VALUES,
    PARTNERS,
    SERVICES,
)


def home(request):
    context = {
        'hero': {
            'badge': 'Технологический лидер 2026',
            'title': 'Цифровые решения нового поколения для вашего бизнеса',
            'subtitle': 'Мы проектируем высоконагруженные IT-системы, строим отказоустойчивые облачные платформы и внедряем интеллектуальную аналитику для компаний по всей Европе.',
            'image': 'images/hero-tech.svg',
        },
        'company_stats': {
            'experience_years': 11,
            'projects_done': 520,
            'sla': '99.98%',
            'total_staff': sum(o.employees for o in OFFICES),
        },
        'featured_services': [s for s in SERVICES if s.is_popular] + [SERVICES[2]],
        'offices': OFFICES[:3],
        'latest_news': [a for a in NEWS_ARTICLES if a.is_featured],
    }
    return render(request, 'home.html', context)


def redirect_home(request):
    return redirect('core:home')


def about(request):
    context = {
        'about_meta': {
            'founded': 2015,
            'total_staff': sum(d.staff_count for d in DEPARTMENTS),
            'active_tab': 'overview',
        },
        'highlights': [
            {
                'tag': '2015 — 2026',
                'title': 'Одиннадцать лет роста',
                'text': 'Последовательное расширение географии присутствия и переход от локальных веб-решений к масштабируемым глобальным платформам.',
                'url': '/about/history/',
                'btn': 'Хронология развития',
            },
            {
                'tag': 'Люди',
                'title': 'Сильная инженерная школа',
                'text': 'Четыре профильных департамента: бэкенд, фронтенд и дизайн, информационная безопасность и лаборатория автоматизированного тестирования.',
                'url': '/about/team/',
                'btn': 'Познакомиться с командой',
            },
            {
                'tag': 'Экосистема',
                'title': 'Технологические альянсы',
                'text': 'Долгосрочное сотрудничество с ведущими облачными провайдерами, телеком-операторами и европейскими университетами.',
                'url': '/about/partners/',
                'btn': 'Наши партнеры',
            },
        ],
        'offices': OFFICES,
    }
    return render(request, 'about.html', context)


def about_history(request):
    context = {
        'active_tab': 'history',
        'milestones': MILESTONES,
        'history_summary': {
            'start_year': 2015,
            'current_year': 2026,
            'years_active': 11,
        },
    }
    return render(request, 'about_history.html', context)


def about_team(request):
    context = {
        'active_tab': 'team',
        'departments': DEPARTMENTS,
        'team_stats': {
            'total_engineers': sum(d.staff_count for d in DEPARTMENTS),
            'offices_count': len(OFFICES),
        },
    }
    return render(request, 'about_team.html', context)


def about_mission(request):
    context = {
        'active_tab': 'mission',
        'values': VALUES,
    }
    return render(request, 'about_mission.html', context)


def about_partners(request):
    context = {
        'active_tab': 'partners',
        'partners': PARTNERS,
    }
    return render(request, 'about_partners.html', context)


def redirect_about(request, *args, **kwargs):
    return redirect('core:about')


def news(request):
    context = {
        'active_tab': 'all',
        'articles': NEWS_ARTICLES,
        'news_meta': {
            'categories': ['Технологии', 'События', 'Пресс-релизы'],
            'featured_total': len([a for a in NEWS_ARTICLES if a.is_featured]),
        },
    }
    return render(request, 'news.html', context)


def news_tech(request):
    context = {
        'active_tab': 'tech',
        'articles': [a for a in NEWS_ARTICLES if a.category_slug == 'tech'],
    }
    return render(request, 'news_tech.html', context)


def news_events(request):
    context = {
        'active_tab': 'events',
        'articles': [a for a in NEWS_ARTICLES if a.category_slug == 'events'],
    }
    return render(request, 'news_events.html', context)


def news_releases(request):
    context = {
        'active_tab': 'releases',
        'articles': [a for a in NEWS_ARTICLES if a.category_slug == 'releases'],
    }
    return render(request, 'news_releases.html', context)


def redirect_news(request, *args, **kwargs):
    return redirect('core:news')


def management(request):
    context = {
        'active_tab': 'all',
        'members': [p for p in PEOPLE if p.group == 'executives'],
        'management_stats': {
            'total_leaders': len(PEOPLE),
            'avg_experience': sum(p.experience_years for p in PEOPLE) // len(PEOPLE),
        },
    }
    return render(request, 'management.html', context)


def management_board(request):
    context = {
        'active_tab': 'board',
        'members': [p for p in PEOPLE if p.group == 'board'],
    }
    return render(request, 'management_board.html', context)


def management_executives(request):
    context = {
        'active_tab': 'executives',
        'members': [p for p in PEOPLE if p.group == 'executives'],
    }
    return render(request, 'management_executives.html', context)


def management_advisors(request):
    context = {
        'active_tab': 'advisors',
        'members': [p for p in PEOPLE if p.group == 'advisors'],
    }
    return render(request, 'management_advisors.html', context)


def redirect_management(request, *args, **kwargs):
    return redirect('core:management')


def _get_office_by_slug(slug):
    for office in OFFICES:
        if office.slug == slug:
            return office
    return OFFICES[0]


def contacts(request):
    context = {
        'active_tab': 'all',
        'offices': OFFICES,
        'hq': {
            'title': 'Центральный офис',
            'address': 'Пресненская набережная, д. 12, Башня «Федерация Восток», этаж 38',
            'schedule': 'Пн — Пт: с 9:00 до 19:00',
        },
    }
    return render(request, 'contacts.html', context)


def contacts_france(request):
    context = {
        'active_tab': 'france',
        'office': _get_office_by_slug('france'),
        'offices': OFFICES,
    }
    return render(request, 'contacts_france.html', context)


def contacts_ukraine(request):
    context = {
        'active_tab': 'ukraine',
        'office': _get_office_by_slug('ukraine'),
        'offices': OFFICES,
    }
    return render(request, 'contacts_ukraine.html', context)


def contacts_austria(request):
    context = {
        'active_tab': 'austria',
        'office': _get_office_by_slug('austria'),
        'offices': OFFICES,
    }
    return render(request, 'contacts_austria.html', context)


def contacts_germany(request):
    context = {
        'active_tab': 'germany',
        'office': _get_office_by_slug('germany'),
        'offices': OFFICES,
    }
    return render(request, 'contacts_germany.html', context)


def redirect_contacts(request, *args, **kwargs):
    return redirect('core:contacts')


def redirect_contacts_france(request):
    return redirect('core:contacts-france')


def redirect_contacts_ukraine(request):
    return redirect('core:contacts-ukraine')


def redirect_contacts_austria(request):
    return redirect('core:contacts-austria')


def redirect_contacts_germany(request):
    return redirect('core:contacts-germany')


def redirect_team(request):
    return redirect('core:about-team')


def page_not_found(request, exception=None):
    return render(
        request,
        '404.html',
        {
            'requested_path': request.path,
            'suggested_links': [
                {'title': 'На главную', 'url': '/', 'primary': True},
                {'title': 'Наши услуги', 'url': '/services/', 'primary': False},
                {'title': 'О компании', 'url': '/about/', 'primary': False},
                {'title': 'Контакты', 'url': '/contacts/', 'primary': False},
            ],
        },
        status=404,
    )
