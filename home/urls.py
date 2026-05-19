from django.urls import include, path

from . import views

urlpatterns = [
    path('', views.HomeView, name='home'),
    path('users/', include('users.urls')),
]