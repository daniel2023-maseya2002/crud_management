from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Person
from django.core.exceptions import ValidationError
import re

class CustomUserCreationForm(UserCreationForm):
    birthday = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})  # HTML5 date picker
    )

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "password1",
            "password2",
            "gender",
            "birthday",
            "address",
            "phone_number"
        ]

    # Override the default clean_password1 to enforce custom rules
    def clean_password1(self):
        password = self.cleaned_data.get("password1")
        pattern = r'^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
        if not re.match(pattern, password):
            raise ValidationError(
                "Password must be at least 8 characters long, include a letter, a number, and a special character."
            )
        return password

    # Override the default clean_password2 to remove built-in 'Enter the same password' message
    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise ValidationError("Passwords do not match")
        return password2


class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ["first_name", "last_name", "email", "phone", "bio"]
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 4}),
        }
