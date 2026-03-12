from django.contrib import admin
from .models import ChatSession


@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    """
    Admin interface for chat sessions.
    """
    list_display = ('student', 'started_at', 'ended_at', 'message_count', 'average_sentiment')
    list_filter = ('started_at',)
    search_fields = ('student__username',)
    readonly_fields = ('started_at',)
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('student')
