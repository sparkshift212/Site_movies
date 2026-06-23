from django.db import models
from core.models import Genre, Category, Country

class Movie(models.Model):
    STATUS_CHOICES = (
        ('Released', 'Released'),
        ('Coming Soon', 'Coming Soon'),
    )

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, max_length=255)
    description = models.TextField()
    poster = models.ImageField(upload_to='movies/posters/', blank=True, null=True)
    backdrop = models.ImageField(upload_to='movies/backdrops/', blank=True, null=True)
    trailer_url = models.URLField(blank=True)
    release_date = models.DateField(blank=True, null=True)
    duration = models.PositiveIntegerField(help_text="Duration in minutes", blank=True, null=True)
    imdb_rating = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True)
    views = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Released')
    
    genres = models.ManyToManyField(Genre, blank=True)
    categories = models.ManyToManyField(Category, blank=True)
    countries = models.ManyToManyField(Country, blank=True)
    language = models.CharField(max_length=100, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
