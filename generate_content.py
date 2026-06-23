import os
import django
import random
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
from django.core.files import File
from django.utils.text import slugify
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cineverse.settings')
django.setup()

from movies.models import Movie
from series.models import Series

def generate_image(title, width, height, bg_color):
    img = Image.new('RGB', (width, height), color=bg_color)
    d = ImageDraw.Draw(img)
    
    # Try to load a generic truetype font, fallback to default
    try:
        font = ImageFont.truetype("arial.ttf", int(height/10))
    except:
        font = ImageFont.load_default()
        
    # Get text box size to center it
    text_bbox = d.textbbox((0,0), title, font=font)
    text_w = text_bbox[2] - text_bbox[0]
    text_h = text_bbox[3] - text_bbox[1]
    
    d.text(((width - text_w) / 2, (height - text_h) / 2), title, fill=(255, 255, 255), font=font)
    
    buf = BytesIO()
    img.save(buf, format='JPEG')
    buf.seek(0)
    return buf

COLORS = ['#1abc9c', '#2ecc71', '#3498db', '#9b59b6', '#34495e', '#e67e22', '#e74c3c', '#c0392b', '#8e44ad', '#2980b9', '#27ae60']

MOVIES = [
    "Avatar 3", "Deadpool & Wolverine", "Dune: Part Two", "Oppenheimer", "Mission: Impossible 8",
    "Joker: Folie à Deux", "The Batman II", "Interstellar", "John Wick 4", "Mad Max: Furiosa",
    "Blade Runner 2049", "The Lion King", "Inception", "The Dark Knight", "Parasite"
]

SERIES = [
    "The Last of Us", "House of the Dragon", "Stranger Things", "Breaking Bad", "Game of Thrones",
    "The Boys", "Severance", "Succession", "Dark", "Peaky Blinders"
]

print("Generating Movies...")
for i, title in enumerate(MOVIES):
    color = random.choice(COLORS)
    poster_buf = generate_image(title, 300, 450, color)
    backdrop_buf = generate_image(title + " Backdrop", 1280, 720, color)
    
    movie, created = Movie.objects.get_or_create(slug=slugify(title), defaults={
        'title': title,
        'description': f"This is an amazing description for {title}. It's full of action and drama.",
        'release_date': date(2024, random.randint(1,12), random.randint(1,28)),
        'imdb_rating': round(random.uniform(7.0, 9.8), 1),
        'featured': True,
        'views': random.randint(1000, 50000)
    })
    
    movie.poster.save(f"{slugify(title)}_poster.jpg", File(poster_buf), save=False)
    movie.backdrop.save(f"{slugify(title)}_backdrop.jpg", File(backdrop_buf), save=True)
    print(f"Created/Updated Movie: {title}")

print("Generating Series...")
for i, title in enumerate(SERIES):
    color = random.choice(COLORS)
    poster_buf = generate_image(title, 300, 450, color)
    backdrop_buf = generate_image(title + " Backdrop", 1280, 720, color)
    
    series, created = Series.objects.get_or_create(slug=slugify(title), defaults={
        'title': title,
        'description': f"This is an epic TV series called {title}. Binge watch it now.",
        'release_date': date(2023, random.randint(1,12), random.randint(1,28)),
        'imdb_rating': round(random.uniform(7.5, 9.9), 1),
        'featured': True,
        'views': random.randint(5000, 100000)
    })
    
    series.poster.save(f"{slugify(title)}_poster.jpg", File(poster_buf), save=False)
    series.backdrop.save(f"{slugify(title)}_backdrop.jpg", File(backdrop_buf), save=True)
    print(f"Created/Updated Series: {title}")

print("All done! Data populated with Pillow-generated images.")
