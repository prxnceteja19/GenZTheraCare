from django import forms
from .models import Counselor, Appointment
from datetime import date


class AppointmentForm(forms.ModelForm):
    """
    Form for booking appointments.
    """
    class Meta:
        model = Appointment
        fields = ('counselor', 'date', 'time', 'duration', 'reason')
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'min': date.today()}),
            'time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control', 'min': 15, 'max': 120}),
            'reason': forms.Textarea(attrs={'rows': 3, 'placeholder': 'What would you like to discuss?', 'class': 'form-control'}),
            'counselor': forms.Select(attrs={'class': 'form-select'}),
        }


class CounselorFilterForm(forms.Form):
    """
    Form for filtering counselors.
    """
    specialization = forms.ChoiceField(
        choices=[('', 'All Specializations')] + list(Counselor.SPECIALIZATION_CHOICES),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
