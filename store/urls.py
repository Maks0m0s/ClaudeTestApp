from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<slug:slug>/', views.category, name='category'),
    path('jersey/<slug:slug>/', views.jersey_detail, name='jersey_detail'),
]
