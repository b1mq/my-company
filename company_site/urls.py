from django.urls import path, include, re_path
from django.shortcuts import redirect
from core import views as core_views

handler404 = 'core.views.page_not_found'


def redirect_to_services(request):
    return redirect('services:index')


urlpatterns = [
    path('', include('core.urls')),
    path('services/', include('services.urls')),
    path('products/', redirect_to_services, name='products-redirect'),
    path('products', redirect_to_services, name='products-redirect-noslash'),
    re_path(r'^(?!static/).*$', core_views.page_not_found, name='not-found'),
]
