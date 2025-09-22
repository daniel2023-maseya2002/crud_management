from django import forms
from django.contrib.auth.forms import UserCreationForm
from  .models import CustomUser, Person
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
def clean_password1(self):
    password = self.cleaned_data.get("password1")
    pattern = r'^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$'
    if not re.match(pattern, password):
        raise ValidationError(
            "Password must be at least 8 characters long, include a letter, a number, and a special character."
        )
    return password

class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ["first_name", "last_name", "email", "phone", "bio"]
        widgets = {
            "bio": forms.Textarea(attrs={"row": 4}),
        }