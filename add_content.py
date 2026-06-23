import os
import django
import urllib.request
from django.core.files import File
from tempfile import NamedTemporaryFile
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cineverse.settings')
django.setup()

from movies.models import Movie
from series.models import Series
from django.utils.text import slugify

MOVIES = [
    {
        'title': 'Spider-Man: No Way Home',
        'description': 'With Spider-Man\'s identity now revealed, Peter asks Doctor Strange for help.',
        'poster_url': 'https://image.tmdb.org/t/p/w500/1g0dhYtq4irTY1R70cq9mLUZX39.jpg',
        'backdrop_url': 'https://image.tmdb.org/t/p/original/iQFcwSGbZcEtyTteXlsnEib2q2I.jpg',
        'release_date': date(2021, 12, 15),
        'imdb_rating': 8.2,
        'featured': True,
    },
    {
        'title': 'The Matrix',
        'description': 'A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.',
        'poster_url': 'https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg',
        'backdrop_url': 'https://image.tmdb.org/t/p/original/ncEsesgOJDNrTUED89hYbA117bw.jpg',
        'release_date': date(1999, 3, 30),
        'imdb_rating': 8.7,
        'featured': True,
    },
    {
        'title': 'Gladiator',
        'description': 'A former Roman General sets out to exact vengeance against the corrupt emperor who murdered his family and sent him into slavery.',
        'poster_url': 'https://image.tmdb.org/t/p/w500/ty8TGRuvJLPUmAR1H1nRIsgwvqV.jpg',
        'backdrop_url': 'https://image.tmdb.org/t/p/original/hQ4pYsIbP22TMXOUDSfC2Q51lBw.jpg',
        'release_date': date(2000, 5, 5),
        'imdb_rating': 8.5,
        'featured': False,
    }
]

SERIES = [
    {
        'title': 'Breaking Bad',
        'description': 'A high school chemistry teacher diagnosed with inoperable lung cancer turns to manufacturing and selling methamphetamine in order to secure his family\'s future.',
        'poster_url': 'https://image.tmdb.org/t/p/w500/ggFHVNu6YYI5L9pCfOacjizRGt.jpg',
        'backdrop_url': 'https://image.tmdb.org/t/p/original/tsRy63Mu5cu8etL1X7ZLyf7m2fU.jpg',
        'release_date': date(2008, 1, 20),
        'imdb_rating': 9.5,
        'featured': True,
    },
    {
        'title': 'Game of Thrones',
        'description': 'Nine noble families fight for control over the lands of Westeros, while an ancient enemy returns after being dormant for millennia.',
        'poster_url': 'https://image.tmdb.org/t/p/w500/1XS1oqL89opfnbLl8WnZY1O1uJx.jpg',
        'backdrop_url': 'https://image.tmdb.org/t/p/original/suopoADq0k8YZr4dQXcU6pToj6s.jpg',
        'release_date': date(2011, 4, 17),
        'imdb_rating': 9.2,
        'featured': True,
    },
    {
        'title': 'Stranger Things',
        'description': 'When a young boy vanishes, a small town uncovers a mystery involving secret experiments, terrifying supernatural forces, and one strange little girl.',
        'poster_url': 'https://image.tmdb.org/t/p/w500/49WJfeN0moxb9IPfGn8AIqMGskD.jpg',
        'backdrop_url': 'https://image.tmdb.org/t/p/original/56v2KjBlU4XaM9tzLNzYzcbOaM.jpg',
        'release_date': date(2016, 7, 15),
        'imdb_rating': 8.7,
        'featured': False,
    }
]

def save_image_from_url(model_instance, field_name, url):
    if not url: return
    try:
        response = urllib.request.urlopen(url)
        img_temp = NamedTemporaryFile(delete=True)
        img_temp.write(response.read())
        img_temp.flush()
        
        file_name = url.split('/')[-1]
        getattr(model_instance, field_name).save(file_name, File(img_temp), save=True)
        print(f"Saved {field_name} for {model_instance.title}")
    except Exception as e:
        print(f"Failed to save {field_name} for {model_instance.title}: {e}")

print("Adding movies...")
for m_data in MOVIES:
    movie, created = Movie.objects.get_or_create(slug=slugify(m_data['title']), defaults={
        'title': m_data['title'],
        'description': m_data['description'],
        'release_date': m_data['release_date'],
        'imdb_rating': m_data['imdb_rating'],
        'featured': m_data['featured']
    })
    
    if created or not movie.poster:
        save_image_from_url(movie, 'poster', m_data['poster_url'])
    if created or not movie.backdrop:
        save_image_from_url(movie, 'backdrop', m_data['backdrop_url'])
        
print("Adding series...")
for s_data in SERIES:
    series, created = Series.objects.get_or_create(slug=slugify(s_data['title']), defaults={
        'title': s_data['title'],
        'description': s_data['description'],
        'release_date': s_data['release_date'],
        'imdb_rating': s_data['imdb_rating'],
        'featured': s_data['featured']
    })
    
    if created or not series.poster:
        save_image_from_url(series, 'poster', s_data['poster_url'])
    if created or not series.backdrop:
        save_image_from_url(series, 'backdrop', s_data['backdrop_url'])

print("Done!")
