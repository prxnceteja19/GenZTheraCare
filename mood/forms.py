from django import forms
from .models import MoodEntry


class MoodEntryForm(forms.ModelForm):
    """
    Form for creating mood entries.
    """
    class Meta:
        model = MoodEntry
        fields = ('mood', 'notes')
        widgets = {
            'mood': forms.RadioSelect(),
            'notes': forms.Textarea(attrs={
                'rows': 3, 
                'placeholder': 'How are you feeling? What happened today?',
                'class': 'form-control'
            }),
        }
