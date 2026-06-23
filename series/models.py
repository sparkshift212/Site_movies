from django.db import models
from core.models import Genre, Category, Country

class Series(models.Model):
    STATUS_CHOICES = (
        ('Returning Series', 'Returning Series'),
        ('Ended', 'Ended'),
        ('Canceled', 'Canceled'),
    )

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, max_length=255)
    description = models.TextField()
    poster = models.ImageField(upload_to='series/posters/', blank=True, null=True)
    backdrop = models.ImageField(upload_to='series/backdrops/', blank=True, null=True)
    trailer_url = models.URLField(blank=True)
    release_date = models.DateField(blank=True, null=True)
    imdb_rating = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True)
    views = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Returning Series')
    
    genres = models.ManyToManyField(Genre, blank=True)
    categories = models.ManyToManyField(Category, blank=True)
    countries = models.ManyToManyField(Country, blank=True)
    language = models.CharField(max_length=100, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Series'

    def __str__(self):
        return self.title

class Season(models.Model):
    series = models.ForeignKey(Series, on_delete=models.CASCADE, related_name='seasons')
    season_number = models.PositiveIntegerField()
    name = models.CharField(max_length=255, blank=True)
    overview = models.TextField(blank=True)
    poster = models.ImageField(upload_to='series/seasons/', blank=True, null=True)
    release_date = models.DateField(blank=True, null=True)

    class Meta:
        unique_together = ('series', 'season_number')

    def __str__(self):
        return f"{self.series.title} - Season {self.season_number}"

class Episode(models.Model):
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name='episodes')
    episode_number = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    overview = models.TextField(blank=True)
    still_path = models.ImageField(upload_to='series/episodes/', blank=True, null=True)
    duration = models.PositiveIntegerField(help_text="Duration in minutes", blank=True, null=True)
    release_date = models.DateField(blank=True, null=True)
    views = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('season', 'episode_number')

    def __str__(self):
        return f"{self.season.series.title} S{self.season.season_number:02d}E{self.episode_number:02d} - {self.title}"
