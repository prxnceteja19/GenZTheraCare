from django.contrib import admin
from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    """
    Admin interface for chat messages.
    """
    list_display = ('student', 'message_preview', 'is_bot', 'sentiment', 'created_at')
    list_filter = ('is_bot', 'sentiment', 'created_at')
    search_fields = ('student__username', 'message')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    
    def message_preview(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    message_preview.short_description = 'Message'
