from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    path('', views.index, name='index'),
    path('cloud/', views.cloud, name='cloud'),
    path('cloud', views.cloud, name='cloud-noslash'),
    path('development/', views.development, name='development'),
    path('development', views.development, name='development-noslash'),
    path('security/', views.security, name='security'),
    path('security', views.security, name='security-noslash'),
    path('ai/', views.ai, name='ai'),
    path('ai', views.ai, name='ai-noslash'),
    path('<path:_>/', views.redirect_services, name='catchall'),
    path('<path:_>', views.redirect_services, name='catchall-noslash'),
]
