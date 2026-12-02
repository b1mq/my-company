from django.shortcuts import render, redirect
from core.entities import SERVICES


def _get_service(slug):
    for item in SERVICES:
        if item.slug == slug:
            return item
    return SERVICES[0]


def index(request):
    context = {
        'active_tab': 'all',
        'services_list': SERVICES,
        'catalog_meta': {
            'popular_count': len([s for s in SERVICES if s.is_popular]),
            'min_price': min(s.price_from for s in SERVICES),
            'sla_standard': '99.98%',
        },
    }
    return render(request, 'services/index.html', context)


def cloud(request):
    context = {
        'active_tab': 'cloud',
        'service': _get_service('cloud'),
        'all_services': SERVICES,
    }
    return render(request, 'services/cloud.html', context)


def development(request):
    context = {
        'active_tab': 'development',
        'service': _get_service('development'),
        'all_services': SERVICES,
    }
    return render(request, 'services/development.html', context)


def security(request):
    context = {
        'active_tab': 'security',
        'service': _get_service('security'),
        'all_services': SERVICES,
    }
    return render(request, 'services/security.html', context)


def ai(request):
    context = {
        'active_tab': 'ai',
        'service': _get_service('ai'),
        'all_services': SERVICES,
    }
    return render(request, 'services/ai.html', context)


def redirect_services(request, *args, **kwargs):
    return redirect('services:index')
