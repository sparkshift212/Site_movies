from django.shortcuts import render, get_object_or_404
from .models import Series
from django.core.paginator import Paginator
from core.models import Genre, Country

def series_list(request):
    series = Series.objects.exclude(status='Canceled').order_by('-release_date')
    
    # Filters
    genre_slug = request.GET.get('genre')
    year = request.GET.get('year')
    country_slug = request.GET.get('country')
    rating = request.GET.get('rating')
    sort_by = request.GET.get('sort', 'newest')
    
    if genre_slug:
        series = series.filter(genres__slug=genre_slug)
    if year:
        series = series.filter(release_date__year=year)
    if country_slug:
        series = series.filter(countries__slug=country_slug)
    if rating:
        series = series.filter(imdb_rating__gte=float(rating))
        
    # Validation and Sort
    valid_sorts = {
        'newest': '-release_date',
        'most_viewed': '-views',
        'rating': '-imdb_rating',
        '-release_date': '-release_date'
    }
    if sort_by in valid_sorts:
        series = series.order_by(valid_sorts[sort_by])

    paginator = Paginator(series.distinct(), 24)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    years = Series.objects.dates('release_date', 'year', order='DESC')
    years = [y.year for y in years]
    
    context = {
        'series': page_obj,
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
        return render(request, 'series/partials/series_grid.html', context)
        
    return render(request, 'series/series_list.html', context)

def series_detail(request, slug):
    series_obj = get_object_or_404(Series, slug=slug)
    related_series = Series.objects.filter(genres__in=series_obj.genres.all()).exclude(id=series_obj.id).distinct()[:5]
    
    context = {
        'series': series_obj,
        'related_series': related_series,
    }
    return render(request, 'series/series_detail.html', context)
