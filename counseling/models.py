from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Counselor(models.Model):
    """
    Model for counselors who can be booked for appointments.
    """
    SPECIALIZATION_CHOICES = [
        ('anxiety', 'Anxiety & Stress'),
        ('depression', 'Depression'),
        ('relationships', 'Relationships'),
        ('academic', 'Academic Stress'),
        ('trauma', 'Trauma & PTSD'),
        ('general', 'General Counseling'),
    ]
    
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=50, choices=SPECIALIZATION_CHOICES)
    experience_years = models.IntegerField(default=0, help_text="Years of experience")
    email = models.EmailField()
    availability = models.TextField(blank=True, help_text="Available times, e.g., Mon-Fri 9am-5pm")
    bio = models.TextField(max_length=500, blank=True)
    profile_photo = models.ImageField(upload_to='counselors/', default='counselors/default.png', blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Counselor'
        verbose_name_plural = 'Counselors'
    
    def __str__(self):
        return f"{self.name} - {self.get_specialization_display()}"
    
    @property
    def upcoming_appointments_count(self):
        return self.appointments.filter(status='scheduled').count()


class Appointment(models.Model):
    """
    Model for student appointments with counselors.
    """
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    ]
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments')
    counselor = models.ForeignKey(Counselor, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    duration = models.IntegerField(default=60, help_text="Duration in minutes")
    reason = models.TextField(help_text="Reason for appointment")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    notes = models.TextField(blank=True, help_text="Notes from counselor")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date', '-time']
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'
    
    def __str__(self):
        return f"{self.student.username} - {self.counselor.name} on {self.date}"
    
    @property
    def is_upcoming(self):
        from django.utils import timezone
        from datetime import datetime
        appointment_datetime = datetime.combine(self.date, self.time)
        return appointment_datetime > timezone.now() and self.status == 'scheduled'
