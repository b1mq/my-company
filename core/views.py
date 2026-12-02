from django.shortcuts import render, redirect


def home(request):
    return render(request, 'home.html')


def redirect_home(request):
    return redirect('core:home')


def about(request):
    return render(request, 'about.html')


def about_history(request):
    return render(request, 'about_history.html')


def about_team(request):
    return render(request, 'about_team.html')


def about_mission(request):
    return render(request, 'about_mission.html')


def about_partners(request):
    return render(request, 'about_partners.html')


def redirect_about(request, *args, **kwargs):
    return redirect('core:about')


def news(request):
    return render(request, 'news.html')


def news_tech(request):
    return render(request, 'news_tech.html')


def news_events(request):
    return render(request, 'news_events.html')


def news_releases(request):
    return render(request, 'news_releases.html')


def redirect_news(request, *args, **kwargs):
    return redirect('core:news')


def management(request):
    return render(request, 'management.html')


def management_board(request):
    return render(request, 'management_board.html')


def management_executives(request):
    return render(request, 'management_executives.html')


def management_advisors(request):
    return render(request, 'management_advisors.html')


def redirect_management(request, *args, **kwargs):
    return redirect('core:management')


def contacts(request):
    return render(request, 'contacts.html')


def contacts_france(request):
    return render(request, 'contacts_france.html')


def contacts_ukraine(request):
    return render(request, 'contacts_ukraine.html')


def contacts_austria(request):
    return render(request, 'contacts_austria.html')


def contacts_germany(request):
    return render(request, 'contacts_germany.html')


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
    return render(request, '404.html', {'requested_path': request.path}, status=404)
