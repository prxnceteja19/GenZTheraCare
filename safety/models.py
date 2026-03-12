from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class CrisisContact(models.Model):
    """
    Emergency helpline contacts.
    """
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    description = models.TextField()
    available_24_7 = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Crisis Contact'
        verbose_name_plural = 'Crisis Contacts'
    
    def __str__(self):
        return self.name


class CrisisAlert(models.Model):
    """
    Track crisis alerts for students.
    """
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='crisis_alerts')
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    trigger_text = models.TextField()
    resolved = models.BooleanField(default=False)
    resolution_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Crisis Alert'
        verbose_name_plural = 'Crisis Alerts'
    
    def __str__(self):
        return f"{self.student.username} - {self.severity} - {self.created_at.strftime('%Y-%m-%d')}"
