import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cineverse.settings')
django.setup()

from movies.models import Movie
from core.models import Genre
from watch.models import Video

def add_sample_movie():
    print("Adding a sample movie to the database...")
    
    # Create or get genres
    action_genre, _ = Genre.objects.get_or_create(name='Action', slug='action')
    scifi_genre, _ = Genre.objects.get_or_create(name='Sci-Fi', slug='sci-fi')
    drama_genre, _ = Genre.objects.get_or_create(name='Drama', slug='drama')
    thriller_genre, _ = Genre.objects.get_or_create(name='Thriller', slug='thriller')
    
    movies_data = [
        {
            "slug": "inception",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/oYuLEt3zVCKq57qu2F8dT7NIa6f.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/8ZTVqvKDQ8emSGUEMjsS4yHAwrp.jpg"
        },
        {
            "slug": "interstellar",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/gEU2QlsUUHXjNPExFcjdp824D9K.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/xJHokMbljvjXpRO5B10OqzZCG4F.jpg"
        },
        {
            "slug": "the-dark-knight",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/dqK9Hag1054tghRQSqLSfrkvQnA.jpg"
        },
        {
            "slug": "parasite",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/7IiTTgloJzvGI1TAYymCfbfl3vT.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/hiKmpZMGZsrkA3cdce8a7Dpos1j.jpg"
        },
        {
            "slug": "avengers-endgame",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/or06FN3Dka5tukK1e9sl16pB3iy.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/7RyHsO4yDXtBv1zUU3mTpHeQ0d5.jpg"
        },
        {
            "slug": "spider-man-across-spider-verse",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/8Vt6mWEReuy4Of61Lnj5Xj704m8.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/4HodYYKEIsGOdinkGi2Ucz6X9i0.jpg"
        },
        {
            "slug": "dune-part-two",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/1pdfLvkbY9ohJlCjQH2JGqpPtIe.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/xOMo8BRK7PfcJv9JCnx7s5hj0PX.jpg"
        },
        {
            "slug": "oppenheimer",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/fm6KqXpk3M2HVveHwCrBRoOoA02.jpg"
        },
        {
            "slug": "john-wick-4",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/vZloFAK7NmvMGKE7VkF5UHaz0I.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/h8gHn0G4jExTqR4wG6Qh6K7qW8r.jpg"
        },
        {
            "slug": "the-matrix",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/icmmSD4vTTDKOq2vvdulafaQiA5.jpg"
        },
        {
            "slug": "joker",
            "poster_url": "https://image.tmdb.org/t/p/w600_and_h900_bestv2/udDclJoHjfpt8c5mIAnrBtcqFUS.jpg",
            "backdrop_url": "https://image.tmdb.org/t/p/original/hZkgoQYus5veEdGntiA1kEQGzi6.jpg"
        }
    ]
    
    import requests
    from django.core.files.base import ContentFile
    
    for data in movies_data:
        try:
            movie = Movie.objects.get(slug=data['slug'])
            print(f"Updating images for {movie.title}...")
            
            # Fetch Poster
            if data.get('poster_url'):
                response = requests.get(data['poster_url'])
                if response.status_code == 200:
                    movie.poster.save(f"{movie.slug}_poster.jpg", ContentFile(response.content), save=False)
            
            # Fetch Backdrop
            if data.get('backdrop_url'):
                response = requests.get(data['backdrop_url'])
                if response.status_code == 200:
                    movie.backdrop.save(f"{movie.slug}_backdrop.jpg", ContentFile(response.content), save=False)
                    
            movie.save()
            print(f"Done: {movie.title}")
        except Movie.DoesNotExist:
            print(f"Movie with slug {data['slug']} not found.")

if __name__ == '__main__':
    add_sample_movie()
