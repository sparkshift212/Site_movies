from django.db import models
from django.conf import settings
from movies.models import Movie
from series.models import Episode
from anime.models import AnimeEpisode

class WatchHistory(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='watch_history')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, blank=True)
    episode = models.ForeignKey(Episode, on_delete=models.CASCADE, null=True, blank=True)
    anime_episode = models.ForeignKey(AnimeEpisode, on_delete=models.CASCADE, null=True, blank=True)
    progress = models.PositiveIntegerField(default=0, help_text="Seconds watched")
    watched_at = models.DateTimeField(auto_now=True)

class Favorite(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='favorites')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, blank=True)
    series = models.ForeignKey('series.Series', on_delete=models.CASCADE, null=True, blank=True)
    anime = models.ForeignKey('anime.Anime', on_delete=models.CASCADE, null=True, blank=True)
    added_at = models.DateTimeField(auto_now_add=True)

class Video(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, blank=True, related_name='videos')
    episode = models.ForeignKey(Episode, on_delete=models.CASCADE, null=True, blank=True, related_name='videos')
    anime_episode = models.ForeignKey(AnimeEpisode, on_delete=models.CASCADE, null=True, blank=True, related_name='videos')
    server_name = models.CharField(max_length=100, default='Main Server')
    video_url = models.URLField()
    quality = models.CharField(max_length=20, choices=(('1080p', '1080p'), ('720p', '720p'), ('480p', '480p')))
    subtitles = models.FileField(upload_to='subtitles/', blank=True, null=True)
