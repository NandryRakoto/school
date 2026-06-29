from django import forms
from django.contrib.auth import get_user_model
from .models import Teacher

User = get_user_model()

class TeacherForm(forms.ModelForm):
    username = forms.CharField()
    first_name = forms.CharField()
    last_name = forms.CharField()
    email = forms.EmailField()
    phone = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput, required=False)

    class Meta:
        model = Teacher
        fields = [
            "salary",
            "photo",
            "cv",
            "hire_date",
        ]

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if not email:
            return email

        qs = User.objects.filter(email=email)
        if self.instance.pk and self.instance.user_id:
            qs = qs.exclude(pk=self.instance.user_id)

        if qs.exists():
            raise forms.ValidationError("Cette adresse email est déjà utilisée.")

        return email

    def clean_username(self):
        username = self.cleaned_data.get("username")
        if not username:
            return username

        qs = User.objects.filter(username=username)
        if self.instance.pk and self.instance.user_id:
            qs = qs.exclude(pk=self.instance.user_id)

        if qs.exists():
            raise forms.ValidationError("Ce nom d'utilisateur est déjà utilisé.")

        return username
    