from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class MoodEntry(models.Model):
    """
    Placeholder model for analytics - uses mood app's model.
    """
    pass


class ChatSession(models.Model):
    """
    Track chat sessions for analytics.
    """
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_sessions')
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(null=True, blank=True)
    message_count = models.IntegerField(default=0)
    average_sentiment = models.FloatField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Chat Session'
        verbose_name_plural = 'Chat Sessions'
