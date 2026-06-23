from rest_framework import viewsets
from movies.models import Movie
from series.models import Series
from .serializers import MovieSerializer, SeriesSerializer

class MovieViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Movie.objects.filter(status='Released')
    serializer_class = MovieSerializer

class SeriesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Series.objects.exclude(status='Canceled')
    serializer_class = SeriesSerializer
