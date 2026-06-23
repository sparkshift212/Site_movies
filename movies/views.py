from django.shortcuts import render, get_object_or_404
from .models import Movie
from django.core.paginator import Paginator
from django.db.models import Count
from core.models import Genre, Country

def movie_list(request):
    movies = Movie.objects.filter(status='Released').order_by('-release_date')
    
    # Filters
    genre_slug = request.GET.get('genre')
    year = request.GET.get('year')
    country_slug = request.GET.get('country')
    rating = request.GET.get('rating')
    sort_by = request.GET.get('sort', 'newest')
    
    if genre_slug:
        movies = movies.filter(genres__slug=genre_slug)
    if year:
        movies = movies.filter(release_date__year=year)
    if country_slug:
        movies = movies.filter(countries__slug=country_slug)
    if rating:
        movies = movies.filter(imdb_rating__gte=float(rating))
        
    # Validation and Sort
    valid_sorts = {
        'newest': '-release_date',
        'most_viewed': '-views',
        'rating': '-imdb_rating',
        '-release_date': '-release_date'
    }
    if sort_by in valid_sorts:
        movies = movies.order_by(valid_sorts[sort_by])

    paginator = Paginator(movies.distinct(), 24)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    years = Movie.objects.dates('release_date', 'year', order='DESC')
    years = [y.year for y in years]
    
    context = {
        'movies': page_obj,
        'genres': Genre.objects.all(),
        'countries': Country.objects.all(),
        'years': years,
        'current_genre': genre_slug,
        'current_year': year,
        'current_country': country_slug,
        'current_rating': rating,
        'current_sort': sort_by,
    }
    
    if request.headers.get('HX-Request'):
        return render(request, 'movies/partials/movie_grid.html', context)
        
    return render(request, 'movies/movie_list.html', context)

def movie_detail(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    related_movies = Movie.objects.filter(genres__in=movie.genres.all()).exclude(id=movie.id).distinct()[:5]
    
    context = {
        'movie': movie,
        'related_movies': related_movies,
    }
    return render(request, 'movies/movie_detail.html', context)
