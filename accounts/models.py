from django.contrib.auth.models import AbstractUser
from django.db import models


class Student(AbstractUser):
    """
    Custom user model for students.
    Extends Django's AbstractUser with additional profile fields.
    """
    YEAR_CHOICES = [
        ('1', 'First Year'),
        ('2', 'Second Year'),
        ('3', 'Third Year'),
        ('4', 'Fourth Year'),
        ('5', 'Fifth Year'),
        ('6', 'Graduate'),
    ]
    
    email = models.EmailField(unique=True)
    university = models.CharField(max_length=200, blank=True)
    year_of_study = models.CharField(max_length=1, choices=YEAR_CHOICES, blank=True)
    bio = models.TextField(blank=True, max_length=500)
    avatar = models.ImageField(upload_to='avatars/', default='avatars/default.png', blank=True)
    phone = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Track mental wellness metrics
    stress_level = models.IntegerField(default=5, help_text="Self-reported stress level 1-10")
    last_mood_check = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
    
    def __str__(self):
        return self.username
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username
