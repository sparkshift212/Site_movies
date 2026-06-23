import os
import django
import random
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
from django.core.files import File
from django.utils.text import slugify

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cineverse.settings')
django.setup()

from movies.models import Movie
from series.models import Series

def generate_image(title, width, height, bg_color):
    img = Image.new('RGB', (width, height), color=bg_color)
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", int(height/10))
    except:
        font = ImageFont.load_default()
        
    text_bbox = d.textbbox((0,0), title, font=font)
    text_w = text_bbox[2] - text_bbox[0]
    text_h = text_bbox[3] - text_bbox[1]
    
    d.text(((width - text_w) / 2, (height - text_h) / 2), title, fill=(255, 255, 255), font=font)
    
    buf = BytesIO()
    img.save(buf, format='JPEG')
    buf.seek(0)
    return buf

COLORS = ['#1abc9c', '#2ecc71', '#3498db', '#9b59b6', '#34495e', '#e67e22', '#e74c3c', '#c0392b', '#8e44ad', '#2980b9', '#27ae60']

print("Updating ALL Movies...")
for movie in Movie.objects.all():
    color = random.choice(COLORS)
    updated = False
    
    if not movie.poster or not movie.poster.name or not os.path.exists(movie.poster.path):
        print(f"Generating poster for movie: {movie.title}")
        poster_buf = generate_image(movie.title, 300, 450, color)
        movie.poster.save(f"{slugify(movie.title)}_poster.jpg", File(poster_buf), save=False)
        updated = True
        
    if not movie.backdrop or not movie.backdrop.name or not os.path.exists(movie.backdrop.path):
        print(f"Generating backdrop for movie: {movie.title}")
        backdrop_buf = generate_image(movie.title + " Backdrop", 1280, 720, color)
        movie.backdrop.save(f"{slugify(movie.title)}_backdrop.jpg", File(backdrop_buf), save=False)
        updated = True
        
    if updated:
        movie.save()
        print(f"Updated images for Movie: {movie.title}")

print("Updating ALL Series...")
for series in Series.objects.all():
    color = random.choice(COLORS)
    updated = False
    
    if not series.poster or not series.poster.name or not os.path.exists(series.poster.path):
        print(f"Generating poster for series: {series.title}")
        poster_buf = generate_image(series.title, 300, 450, color)
        series.poster.save(f"{slugify(series.title)}_poster.jpg", File(poster_buf), save=False)
        updated = True
        
    if not series.backdrop or not series.backdrop.name or not os.path.exists(series.backdrop.path):
        print(f"Generating backdrop for series: {series.title}")
        backdrop_buf = generate_image(series.title + " Backdrop", 1280, 720, color)
        series.backdrop.save(f"{slugify(series.title)}_backdrop.jpg", File(backdrop_buf), save=False)
        updated = True
        
    if updated:
        series.save()
        print(f"Updated images for Series: {series.title}")

print("All done! All missing images have been generated.")
