from django.contrib import admin
from .models import WatchHistory, Favorite, Video

admin.site.register(WatchHistory)
admin.site.register(Favorite)
admin.site.register(Video)
