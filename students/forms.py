from django import forms
from .models import Student , SchoolClass
from account.models import User


class StudentForm(forms.ModelForm):
    existing_parent = forms.CharField(
        required=False
    )
    
    
    parent_first_name = forms.CharField(required=False)
    parent_last_name = forms.CharField(required=False)
    parent_phone = forms.CharField(required=False)
    
    class Meta:
        model = Student
        fields = [
            "first_name",
            "last_name",
            "registration_number",
            "birth_date",
            "photo",
            "status",
        ]
from django import forms

from academics.models import AcademicYear
from .models import Enrollment


class EnrollmentBulkForm(forms.Form):

    school_class = forms.ModelChoiceField(
        queryset=SchoolClass.objects.all()
    )

    students = forms.ModelMultipleChoiceField(
        queryset=Student.objects.all(),
        widget=forms.CheckboxSelectMultiple
    )