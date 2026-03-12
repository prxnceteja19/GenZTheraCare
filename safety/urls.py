from django.urls import path
from . import views

urlpatterns = [
    path('emergency/', views.emergency_support, name='emergency_support'),
    path('resources/', views.safety_resources, name='safety_resources'),
    path('history/', views.crisis_history, name='crisis_history'),
]
