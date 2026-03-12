from django.urls import path
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def home(request):
    """Home page view."""
    return render(request, 'core/home.html')


def about(request):
    """About page view."""
    return render(request, 'core/about.html')


def features(request):
    """Features page view."""
    return render(request, 'core/features.html')


@login_required
def dashboard(request):
    """User dashboard view - redirects to analytics."""
    from django.shortcuts import redirect
    return redirect('analytics')


urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('features/', features, name='features'),
    path('dashboard/', dashboard, name='dashboard'),
]
