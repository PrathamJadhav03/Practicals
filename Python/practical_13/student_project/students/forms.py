from django import forms
import re
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'student_id', 'name', 'email', 'course',
            'semester', 'marks', 'phone', 'address'
        ]
        widgets = {
            'student_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Student ID'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter Email'}),
            'course': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Course'}),
            'semester': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter Semester (1-8)', 'min': 1, 'max': 8}),
            'marks': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter Marks (0-100)', 'min': 0, 'max': 100, 'step': '0.01'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter 10-digit Phone'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter Address'}),
        }

    def clean_semester(self):
        semester = self.cleaned_data.get('semester')
        if semester is None or semester < 1 or semester > 8:
            raise forms.ValidationError('Semester must be between 1 and 8.')
        return semester

    def clean_marks(self):
        marks = self.cleaned_data.get('marks')
        if marks is None or marks < 0 or marks > 100:
            raise forms.ValidationError('Marks must be between 0 and 100.')
        return marks

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        if not re.fullmatch(r'[6-9]\d{9}', phone):
            raise forms.ValidationError('Enter a valid 10-digit Indian mobile number starting with 6-9.')
        return phone


class StudentSearchForm(forms.Form):
    query = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search by name, ID or course...'
        })
    )
