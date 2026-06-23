from django.shortcuts import render
from django.db.models import Q
from movies.models import Movie
from series.models import Series

def search_results(request):
    query = request.GET.get('q', '')
    movies = []
    series = []
    if query:
        movies = Movie.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)).distinct()
        series = Series.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)).distinct()
        
    context = {
        'query': query,
        'movies': movies,
        'series': series,
    }
    return render(request, 'search/search_results.html', context)

def live_search(request):
    query = request.GET.get('q', '')
    movies = []
    series = []
    if len(query) > 2:
        movies = Movie.objects.filter(title__icontains=query)[:5]
        series = Series.objects.filter(title__icontains=query)[:5]
        
    context = {
        'movies': movies,
        'series': series,
        'query': query,
    }
    return render(request, 'search/partials/live_search_results.html', context)
