from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'instructor', 'duration', 'max_students']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Course title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'instructor': forms.TextInput(attrs={'class': 'form-control'}),
            'duration': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 3 months'}),
            'max_students': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if len(title) < 3:
            raise forms.ValidationError('Course title must be at least 3 characters long.')
        return title

    def clean_instructor(self):
        instructor = self.cleaned_data.get('instructor', '').strip()
        if len(instructor) < 2:
            raise forms.ValidationError('Instructor name must be at least 2 characters long.')
        return instructor

    def clean_max_students(self):
        max_students = self.cleaned_data.get('max_students')
        if max_students is None or max_students < 1:
            raise forms.ValidationError('Maximum students must be at least 1.')
        if self.instance and self.instance.pk:
            current_enrolled = self.instance.enrolled_count()
            if max_students < current_enrolled:
                raise forms.ValidationError(
                    f'Cannot set max students below current enrollment ({current_enrolled}).'
                )
        return max_students


class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in self.fields:
            self.fields[field_name].widget.attrs['class'] = 'form-control'

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email address already exists.')
        return email
