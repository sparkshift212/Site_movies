from celery import shared_task
from core.tmdb import tmdb_client

@shared_task
def sync_tmdb_genres():
    tmdb_client.fetch_genres()
    return "Genres synced"

@shared_task
def sync_trending_movies():
    tmdb_client.fetch_trending_movies()
    return "Trending movies synced"
