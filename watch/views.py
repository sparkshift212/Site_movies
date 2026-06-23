from django.shortcuts import render, get_object_or_404
from django.contrib.contenttypes.models import ContentType
from movies.models import Movie
from series.models import Episode
from anime.models import AnimeEpisode
from .models import Video, WatchHistory
from comments.models import Comment

def update_watch_history(request, item_type, obj):
    if request.user.is_authenticated:
        if item_type == 'movie':
            history, created = WatchHistory.objects.get_or_create(user=request.user, movie=obj)
        elif item_type == 'series':
            history, created = WatchHistory.objects.get_or_create(user=request.user, episode=obj)
        elif item_type == 'anime':
            history, created = WatchHistory.objects.get_or_create(user=request.user, anime_episode=obj)
        
        # update watched_at via save
        history.save()

def watch_movie(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    videos = movie.videos.all()
    
    # Increase views
    movie.views += 1
    movie.save()
    
    update_watch_history(request, 'movie', movie)
    
    # Get comments
    content_type = ContentType.objects.get_for_model(Movie)
    comments = Comment.objects.filter(content_type=content_type, object_id=movie.id, parent=None).order_by('-created_at')
    
    context = {
        'item': movie,
        'item_type': 'movie',
        'title': movie.title,
        'description': movie.description,
        'videos': videos,
        'comments': comments,
    }
    return render(request, 'watch/watch.html', context)

def watch_series(request, slug, season, episode):
    episode_obj = get_object_or_404(Episode, season__series__slug=slug, season__season_number=season, episode_number=episode)
    videos = episode_obj.videos.all()
    
    episode_obj.views += 1
    episode_obj.save()
    
    update_watch_history(request, 'series', episode_obj)
    
    content_type = ContentType.objects.get_for_model(Episode)
    comments = Comment.objects.filter(content_type=content_type, object_id=episode_obj.id, parent=None).order_by('-created_at')
    
    context = {
        'item': episode_obj,
        'item_type': 'series',
        'title': f"{episode_obj.season.series.title} - S{season:02d}E{episode:02d}",
        'description': episode_obj.overview,
        'videos': videos,
        'comments': comments,
        'series': episode_obj.season.series,
    }
    return render(request, 'watch/watch.html', context)

def watch_anime(request, slug, season, episode):
    episode_obj = get_object_or_404(AnimeEpisode, season__anime__slug=slug, season__season_number=season, episode_number=episode)
    videos = episode_obj.videos.all()
    
    episode_obj.views += 1
    episode_obj.save()
    
    update_watch_history(request, 'anime', episode_obj)
    
    content_type = ContentType.objects.get_for_model(AnimeEpisode)
    comments = Comment.objects.filter(content_type=content_type, object_id=episode_obj.id, parent=None).order_by('-created_at')
    
    context = {
        'item': episode_obj,
        'item_type': 'anime',
        'title': f"{episode_obj.season.anime.title} - S{season:02d}E{episode:02d}",
        'description': "",
        'videos': videos,
        'comments': comments,
        'anime': episode_obj.season.anime,
    }
    return render(request, 'watch/watch.html', context)
