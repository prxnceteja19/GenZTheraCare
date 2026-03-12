from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import CrisisContact, CrisisAlert
from .crisis_detection import get_crisis_resources, get_support_resources


def emergency_support(request):
    """
    Display emergency support page with crisis helplines.
    """
    crisis_contacts = CrisisContact.objects.filter(is_active=True)
    crisis_resources = get_crisis_resources()
    support_resources = get_support_resources()
    
    return render(request, 'safety/emergency_support.html', {
        'crisis_contacts': crisis_contacts,
        'crisis_resources': crisis_resources,
        'support_resources': support_resources,
    })


@login_required
def safety_resources(request):
    """
    Display safety and wellness resources page.
    """
    crisis_resources = get_crisis_resources()
    
    return render(request, 'safety/resources.html', {
        'crisis_resources': crisis_resources,
    })


@login_required
def crisis_history(request):
    """
    Display student's crisis alert history.
    """
    alerts = CrisisAlert.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'safety/crisis_history.html', {'alerts': alerts})
