from django.shortcuts import render, redirect


def index(request):
    return render(request, 'services/index.html')


def cloud(request):
    return render(request, 'services/cloud.html')


def development(request):
    return render(request, 'services/development.html')


def security(request):
    return render(request, 'services/security.html')


def ai(request):
    return render(request, 'services/ai.html')


def redirect_services(request, *args, **kwargs):
    return redirect('services:index')
