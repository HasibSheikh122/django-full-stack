from django import forms
from .models import Student

class StudentFrom(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name','roll','department']