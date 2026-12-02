def company_globals(request):
    return {
        'site_meta': {
            'brand_name': 'ТехноСфера',
            'founded_year': 2015,
            'current_year': 2026,
            'tagline': 'Инновационные IT-решения для бизнеса',
            'hotline': '+7 (495) 700-00-24',
            'support_line': '8 (800) 555-35-35',
            'email': 'info@technosfera.example',
            'support_email': 'support@technosfera.example',
            'sla_guarantee': '99.98%',
            'projects_done': 520,
        },
        'global_offices': [
            {'name': 'Франция', 'city': 'Париж', 'url': '/contacts/france/'},
            {'name': 'Украина', 'city': 'Киев', 'url': '/contacts/ukraine/'},
            {'name': 'Австрия', 'city': 'Вена', 'url': '/contacts/austria/'},
            {'name': 'Германия', 'city': 'Берлин', 'url': '/contacts/germany/'},
        ],
        'global_services': [
            {'name': 'Облачная инфраструктура', 'url': '/services/cloud/'},
            {'name': 'Заказная разработка', 'url': '/services/development/'},
            {'name': 'Кибербезопасность', 'url': '/services/security/'},
            {'name': 'ИИ и аналитика', 'url': '/services/ai/'},
        ],
    }
