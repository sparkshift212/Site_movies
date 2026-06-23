from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from watch.models import WatchHistory, Favorite
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

@login_required
def profile(request):
    history = WatchHistory.objects.filter(user=request.user).order_by('-watched_at')[:20]
    favorites = Favorite.objects.filter(user=request.user).order_by('-added_at')
    
    context = {
        'history': history,
        'favorites': favorites,
    }
    return render(request, 'accounts/profile.html', context)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! You can now login.')
            return redirect('login')
    else:
        form = UserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})
