from django.db import models
from core.models import Genre, Category, Country

class Anime(models.Model):
    STATUS_CHOICES = (
        ('Currently Airing', 'Currently Airing'),
        ('Finished Airing', 'Finished Airing'),
        ('Not yet aired', 'Not yet aired'),
    )

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, max_length=255)
    description = models.TextField()
    poster = models.ImageField(upload_to='anime/posters/', blank=True, null=True)
    backdrop = models.ImageField(upload_to='anime/backdrops/', blank=True, null=True)
    trailer_url = models.URLField(blank=True)
    release_date = models.DateField(blank=True, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True)
    views = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Currently Airing')
    
    genres = models.ManyToManyField(Genre, blank=True)
    categories = models.ManyToManyField(Category, blank=True)
    language = models.CharField(max_length=100, default='Japanese')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class AnimeSeason(models.Model):
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE, related_name='seasons')
    season_number = models.PositiveIntegerField()
    name = models.CharField(max_length=255, blank=True)
    
    class Meta:
        unique_together = ('anime', 'season_number')

    def __str__(self):
        return f"{self.anime.title} - Season {self.season_number}"

class AnimeEpisode(models.Model):
    season = models.ForeignKey(AnimeSeason, on_delete=models.CASCADE, related_name='episodes')
    episode_number = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    still_path = models.ImageField(upload_to='anime/episodes/', blank=True, null=True)
    duration = models.PositiveIntegerField(help_text="Duration in minutes", blank=True, null=True)
    views = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('season', 'episode_number')

    def __str__(self):
        return f"{self.season.anime.title} E{self.episode_number:02d} - {self.title}"
