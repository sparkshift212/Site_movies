from django.urls import path
from . import views

urlpatterns = [
    path('', views.search_results, name='search_results'),
    path('live/', views.live_search, name='live_search'),
]
