from django.urls import path
from . import views

urlpatterns = [
    path('', views.analytics_dashboard, name='analytics'),
    path('insights/', views.mood_insights, name='mood_insights'),
]
