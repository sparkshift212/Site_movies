from django.urls import path
from . import views

urlpatterns = [
    path('movie/<slug:slug>/', views.watch_movie, name='watch_movie'),
    path('series/<slug:slug>/season/<int:season>/episode/<int:episode>/', views.watch_series, name='watch_series'),
    path('anime/<slug:slug>/season/<int:season>/episode/<int:episode>/', views.watch_anime, name='watch_anime'),
]
