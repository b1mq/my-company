import re
from django import template

register = template.Library()


@register.filter(name='format_euro')
def format_euro(value):
    try:
        amount = int(value)
        formatted = f'{amount:,}'.replace(',', ' ')
        return f'от {formatted} €'
    except (ValueError, TypeError):
        return value


@register.filter(name='ru_years')
def ru_years(value):
    try:
        years = int(value)
    except (ValueError, TypeError):
        return value
    last_two = years % 100
    last_one = years % 10
    if 11 <= last_two <= 19:
        word = 'лет'
    elif last_one == 1:
        word = 'год'
    elif 2 <= last_one <= 4:
        word = 'года'
    else:
        word = 'лет'
    return f'{years} {word}'


@register.filter(name='phone_href')
def phone_href(value):
    if not value:
        return ''
    cleaned = re.sub(r'[^\d+]', '', str(value))
    return f'tel:{cleaned}'


@register.filter(name='read_time')
def read_time(value):
    try:
        minutes = int(value)
        return f'{minutes} мин чтения'
    except (ValueError, TypeError):
        return ''
