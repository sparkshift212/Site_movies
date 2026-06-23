import requests
from django.conf import settings
from django.utils.text import slugify
from core.models import Genre
from movies.models import Movie
from series.models import Series

class TMDBClient:
    def __init__(self):
        self.api_key = getattr(settings, 'TMDB_API_KEY', 'your_tmdb_api_key')
        self.base_url = 'https://api.themoviedb.org/3'
        self.headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json;charset=utf-8'
        }

    def fetch_genres(self):
        url = f"{self.base_url}/genre/movie/list?api_key={self.api_key}"
        response = requests.get(url)
        if response.status_code == 200:
            genres = response.json().get('genres', [])
            for genre_data in genres:
                Genre.objects.get_or_create(
                    id=genre_data['id'],
                    defaults={'name': genre_data['name'], 'slug': slugify(genre_data['name'])}
                )

    def fetch_trending_movies(self):
        url = f"{self.base_url}/trending/movie/day?api_key={self.api_key}"
        response = requests.get(url)
        if response.status_code == 200:
            movies = response.json().get('results', [])
            for item in movies:
                movie, created = Movie.objects.update_or_create(
                    slug=slugify(item['title']),
                    defaults={
                        'title': item['title'],
                        'description': item['overview'],
                        'release_date': item.get('release_date'),
                        'imdb_rating': item.get('vote_average'),
                        'poster': f"https://image.tmdb.org/t/p/w500{item.get('poster_path')}" if item.get('poster_path') else None,
                        'backdrop': f"https://image.tmdb.org/t/p/w1280{item.get('backdrop_path')}" if item.get('backdrop_path') else None,
                        'featured': True
                    }
                )
                if 'genre_ids' in item:
                    genres = Genre.objects.filter(id__in=item['genre_ids'])
                    movie.genres.set(genres)

tmdb_client = TMDBClient()
