from django.urls import path
from . import views

urlpatterns = [
    path('', views.anime_list, name='anime_list'),
    path('<slug:slug>/', views.anime_detail, name='anime_detail'),
]
