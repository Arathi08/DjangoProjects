from django import forms
from studentmanagementapp.models import Student


class AddStudent(forms.ModelForm):
    class Meta:
        model = Student
        fields ='__all__'


