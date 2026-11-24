from django.shortcuts import render

def home(request, *args, **kwargs):
    return render(request, 'home.html')

def news(request, *args, **kwargs):
    return render(request, 'news.html')

def news_tech(request, *args, **kwargs):
    return render(request, 'news_tech.html')

def news_events(request, *args, **kwargs):
    return render(request, 'news_events.html')

def management(request, *args, **kwargs):
    return render(request, 'management.html')

def management_board(request, *args, **kwargs):
    return render(request, 'management_board.html')

def management_executives(request, *args, **kwargs):
    return render(request, 'management_executives.html')

def about(request, *args, **kwargs):
    return render(request, 'about.html')

def about_history(request, *args, **kwargs):
    return render(request, 'about_history.html')

def about_team(request, *args, **kwargs):
    return render(request, 'about_team.html')

def about_mission(request, *args, **kwargs):
    return render(request, 'about_mission.html')

def contacts(request, *args, **kwargs):
    return render(request, 'contacts.html')

def contacts_france(request, *args, **kwargs):
    return render(request, 'contacts_france.html')

def contacts_ukraine(request, *args, **kwargs):
    return render(request, 'contacts_ukraine.html')

def contacts_austria(request, *args, **kwargs):
    return render(request, 'contacts_austria.html')
