from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class MoodEntry(models.Model):
    """
    Model for tracking daily mood entries.
    """
    MOOD_CHOICES = [
        ('happy', '😊 Happy'),
        ('neutral', '😐 Neutral'),
        ('sad', '😢 Sad'),
        ('anxious', '😰 Anxious'),
    ]
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mood_entries')
    mood = models.CharField(max_length=20, choices=MOOD_CHOICES)
    notes = models.TextField(blank=True, max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # AI-derived sentiment score (-1 to 1)
    sentiment_score = models.FloatField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Mood Entry'
        verbose_name_plural = 'Mood Entries'
    
    def __str__(self):
        return f"{self.student.username} - {self.get_mood_display()} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
    
    @property
    def mood_emoji(self):
        mood_map = {
            'happy': '😊',
            'neutral': '😐',
            'sad': '😢',
            'anxious': '😰',
        }
        return mood_map.get(self.mood, '❓')
