from django.contrib import admin
from .models import MoodEntry


@admin.register(MoodEntry)
class MoodEntryAdmin(admin.ModelAdmin):
    """
    Admin interface for mood entries.
    """
    list_display = ('student', 'mood', 'sentiment_score', 'created_at')
    list_filter = ('mood', 'created_at')
    search_fields = ('student__username', 'notes')
    readonly_fields = ('created_at', 'updated_at', 'sentiment_score')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'
