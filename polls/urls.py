from django.urls import path
from . import views
from .views import form_view, home_view, login_view, signup_view


urlpatterns = [ 
    path('', views.index, name='index'),
    path("form/", form_view, name='form'),
    path("home/", views.home_view, name='home'),
    path("login/", views.login_view, name='login'),
    path("signup/", views.signup_view, name='signup'),
]