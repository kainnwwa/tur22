from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('korea/', views.korea_tour, name='korea_tour'), 
]