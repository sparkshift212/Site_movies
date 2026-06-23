from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from core.models import Genre, Country
from .models import Anime

def anime_list(request):
    anime_qs = Anime.objects.exclude(status='Not yet aired').order_by('-release_date')
    
    # Filters
    genre_slug = request.GET.get('genre')
    year = request.GET.get('year')
    rating = request.GET.get('rating')
    sort_by = request.GET.get('sort', 'newest')
    
    if genre_slug:
        anime_qs = anime_qs.filter(genres__slug=genre_slug)
    if year:
        anime_qs = anime_qs.filter(release_date__year=year)
    if rating:
        anime_qs = anime_qs.filter(rating__gte=float(rating))
        
    # Validation and Sort
    valid_sorts = {
        'newest': '-release_date',
        'most_viewed': '-views',
        'rating': '-rating',
        '-release_date': '-release_date'
    }
    if sort_by in valid_sorts:
        anime_qs = anime_qs.order_by(valid_sorts[sort_by])

    paginator = Paginator(anime_qs.distinct(), 24)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    years = Anime.objects.dates('release_date', 'year', order='DESC')
    years = [y.year for y in years]
    
    context = {
        'animes': page_obj,
        'genres': Genre.objects.all(),
        'years': years,
        'current_genre': genre_slug,
        'current_year': year,
        'current_rating': rating,
        'current_sort': sort_by,
    }
    
    if request.headers.get('HX-Request'):
        return render(request, 'anime/partials/anime_grid.html', context)
        
    return render(request, 'anime/anime_list.html', context)

def anime_detail(request, slug):
    anime_obj = get_object_or_404(Anime, slug=slug)
    related_animes = Anime.objects.filter(genres__in=anime_obj.genres.all()).exclude(id=anime_obj.id).distinct()[:5]
    
    context = {
        'anime': anime_obj,
        'related_animes': related_animes,
    }
    return render(request, 'anime/anime_detail.html', context)
