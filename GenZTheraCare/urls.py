from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('mood/', include('mood.urls')),
    path('chatbot/', include('chatbot.urls')),
    path('forum/', include('forum.urls')),
    path('counseling/', include('counseling.urls')),
    path('analytics/', include('analytics.urls')),
    path('safety/', include('safety.urls')),
    path('', include('GenZTheraCare.core_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
