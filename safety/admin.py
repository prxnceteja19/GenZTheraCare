from django.contrib import admin
from .models import CrisisContact, CrisisAlert


@admin.register(CrisisContact)
class CrisisContactAdmin(admin.ModelAdmin):
    """
    Admin interface for crisis contacts.
    """
    list_display = ('name', 'phone', 'available_24_7', 'is_active')
    list_filter = ('available_24_7', 'is_active')
    search_fields = ('name', 'description')


@admin.register(CrisisAlert)
class CrisisAlertAdmin(admin.ModelAdmin):
    """
    Admin interface for crisis alerts.
    """
    list_display = ('student', 'severity', 'resolved', 'created_at')
    list_filter = ('severity', 'resolved', 'created_at')
    search_fields = ('student__username', 'trigger_text')
    readonly_fields = ('created_at',)
    list_editable = ('resolved',)
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('student')
