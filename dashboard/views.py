from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from movies.models import Movie
from series.models import Series
from accounts.models import User
from watch.models import WatchHistory

@staff_member_required
def dashboard_home(request):
    total_movies = Movie.objects.count()
    total_series = Series.objects.count()
    total_users = User.objects.count()
    total_views = WatchHistory.objects.count()

    context = {
        'total_movies': total_movies,
        'total_series': total_series,
        'total_users': total_users,
        'total_views': total_views,
    }
    return render(request, 'dashboard/index.html', context)
