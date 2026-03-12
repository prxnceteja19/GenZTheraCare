from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import date
from .models import Counselor, Appointment
from .forms import AppointmentForm, CounselorFilterForm


def counselor_list(request):
    """
    Display list of available counselors with filtering.
    """
    form = CounselorFilterForm(request.GET)
    counselors = Counselor.objects.filter(is_available=True)
    
    specialization = request.GET.get('specialization')
    if specialization:
        counselors = counselors.filter(specialization=specialization)
    
    return render(request, 'counseling/counselor_list.html', {
        'counselors': counselors,
        'form': form,
    })


def counselor_detail(request, counselor_id):
    """
    Display counselor details.
    """
    counselor = get_object_or_404(Counselor, id=counselor_id)
    return render(request, 'counseling/counselor_detail.html', {'counselor': counselor})


@login_required
def book_appointment(request, counselor_id=None):
    """
    Book an appointment with a counselor.
    """
    counselor = None
    if counselor_id:
        counselor = get_object_or_404(Counselor, id=counselor_id, is_available=True)
    
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.student = request.user
            appointment.save()
            messages.success(request, 'Your appointment has been booked successfully!')
            return redirect('my_appointments')
    else:
        initial_data = {}
        if counselor:
            initial_data['counselor'] = counselor
        form = AppointmentForm(initial=initial_data)
        
        # Filter to only available counselors
        form.fields['counselor'].queryset = Counselor.objects.filter(is_available=True)
    
    return render(request, 'counseling/book_appointment.html', {
        'form': form,
        'counselor': counselor,
    })


@login_required
def my_appointments(request):
    """
    Display student's appointments.
    """
    appointments = Appointment.objects.filter(student=request.user).order_by('-date', '-time')
    
    return render(request, 'counseling/my_appointments.html', {
        'appointments': appointments,
    })


@login_required
def cancel_appointment(request, appointment_id):
    """
    Cancel an appointment.
    """
    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        student=request.user,
        status='scheduled'
    )
    
    if request.method == 'POST':
        appointment.status = 'cancelled'
        appointment.save()
        messages.success(request, 'Your appointment has been cancelled.')
        return redirect('my_appointments')
    
    return render(request, 'counseling/cancel_appointment.html', {'appointment': appointment})


@login_required
def delete_appointment(request, appointment_id):
    """
    Delete an appointment by ID.
    Only the logged-in student who created the appointment can delete it.
    """
    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        student=request.user
    )
    
    appointment.delete()
    messages.success(request, 'Your appointment has been deleted.')
    
    # Redirect back to the page the user came from
    referer = request.META.get('HTTP_REFERER')
    if referer:
        return redirect(referer)
    return redirect('my_appointments')


# Counselor dashboard views (for staff/admin)
@login_required
def counselor_dashboard(request):
    """
    Dashboard for counselors to view their appointments.
    """
    if not request.user.is_staff and not request.user.groups.filter(name='counselors').exists():
        messages.error(request, 'You do not have permission to view this page.')
        return redirect('dashboard')
    
    appointments = Appointment.objects.filter(
        counselor__email=request.user.email
    ).order_by('date', 'time')
    
    upcoming = appointments.filter(status='scheduled', date__gte=date.today())
    past = appointments.filter(status='completed')[:10]
    
    return render(request, 'counseling/counselor_dashboard.html', {
        'appointments': appointments,
        'upcoming': upcoming,
        'past': past,
    })
