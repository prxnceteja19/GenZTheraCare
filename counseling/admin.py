from django.contrib import admin
from .models import Counselor, Appointment


@admin.register(Counselor)
class CounselorAdmin(admin.ModelAdmin):
    """
    Admin interface for counselors.
    """
    list_display = ('name', 'specialization', 'experience_years', 'email', 'is_available')
    list_filter = ('specialization', 'is_available')
    search_fields = ('name', 'email', 'bio')
    list_editable = ('is_available',)
    readonly_fields = ('created_at',)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    """
    Admin interface for appointments.
    """
    list_display = ('student', 'counselor', 'date', 'time', 'status')
    list_filter = ('status', 'date', 'counselor')
    search_fields = ('student__username', 'counselor__name', 'reason')
    readonly_fields = ('created_at', 'updated_at')
    list_editable = ('status',)
    date_hierarchy = 'date'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('student', 'counselor')
