from django.shortcuts import render

def home(request, *args, **kwargs):
    return render(request, 'home.html')

def news(request, *args, **kwargs):
    return render(request, 'news.html')

def management(request, *args, **kwargs):
    return render(request, 'management.html')

def about(request, *args, **kwargs):
    return render(request, 'about.html')

def contacts(request, *args, **kwargs):
    return render(request, 'contacts.html')
