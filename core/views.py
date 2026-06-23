from django.shortcuts import render
from movies.models import Movie
from series.models import Series, Episode
from anime.models import Anime
from core.models import Banner
from watch.models import WatchHistory

def index(request):
    banners = Banner.objects.filter(is_active=True)[:5]
    if not banners.exists():
        # Fallback to featured movies with backdrops if no banners
        banners = Movie.objects.filter(featured=True).exclude(backdrop__isnull=True).exclude(backdrop__exact='').order_by('-created_at')[:5]
        
    trending_movies = Movie.objects.filter(featured=True).order_by('-views')[:15]
    latest_movies = Movie.objects.filter(status='Released').order_by('-release_date')[:15]
    top_rated_movies = Movie.objects.order_by('-imdb_rating')[:15]
    
    popular_series = Series.objects.order_by('-views')[:15]
    latest_episodes = Episode.objects.select_related('season__series').order_by('-release_date')[:15]
    
    trending_cartoons = Anime.objects.order_by('-views')[:15]
    
    continue_watching = []
    if request.user.is_authenticated:
        continue_watching = WatchHistory.objects.filter(user=request.user).order_by('-updated_at')[:15]
    
    context = {
        'banners': banners,
        'trending_movies': trending_movies,
        'latest_movies': latest_movies,
        'top_rated_movies': top_rated_movies,
        'popular_series': popular_series,
        'latest_episodes': latest_episodes,
        'trending_cartoons': trending_cartoons,
        'continue_watching': continue_watching,
    }
    return render(request, 'core/index.html', context)
