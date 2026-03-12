from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Student


@admin.register(Student)
class StudentAdmin(UserAdmin):
    """
    Admin interface for Student model.
    """
    list_display = ('username', 'email', 'first_name', 'last_name', 
                    'university', 'year_of_study', 'is_staff', 'is_active')
    list_filter = ('year_of_study', 'is_staff', 'is_active', 'university')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Student Info', {'fields': ('university', 'year_of_study', 'bio', 
                                      'phone', 'stress_level', 'last_mood_check')}),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Student Info', {'fields': ('university', 'year_of_study')}),
    )
