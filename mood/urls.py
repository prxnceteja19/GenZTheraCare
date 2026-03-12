from django.urls import path
from . import views

urlpatterns = [
    path('', views.mood_tracker, name='mood_tracker'),
    path('log/', views.log_mood, name='log_mood'),
    path('history/', views.mood_history, name='mood_history'),
]
