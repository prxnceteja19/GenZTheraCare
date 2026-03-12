from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import Student


class StudentRegistrationForm(UserCreationForm):
    """
    Form for student registration with additional fields.
    """
    email = forms.EmailField(required=True)
    university = forms.CharField(max_length=200, required=False)
    year_of_study = forms.ChoiceField(choices=Student.YEAR_CHOICES, required=False)
    
    class Meta:
        model = Student
        fields = ('username', 'email', 'first_name', 'last_name', 
                  'university', 'year_of_study', 'password1', 'password2')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.university = self.cleaned_data.get('university', '')
        user.year_of_study = self.cleaned_data.get('year_of_study', '')
        if commit:
            user.save()
        return user


class StudentProfileForm(forms.ModelForm):
    """
    Form for editing student profile.
    """
    class Meta:
        model = Student
        fields = ('first_name', 'last_name', 'email', 'university', 
                  'year_of_study', 'bio', 'phone')
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell us about yourself...'}),
        }
