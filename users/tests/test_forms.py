from django.test import TestCase
from users.forms import CustomUserCreationForm
from users.models import CustomUser


class CustomUserCreationFormTests(TestCase):

    def test_form_valid_data(self):
        """Form should be valid with correct data"""
        form_data = {
            "username": "formuser",
            "email": "formuser@example.com",
            "gender": "M",
            "birthday": "1995-06-15",
            "address": "Kigali",
            "phone_number": "0788888888",
            "password1": "Strong@123",
            "password2": "Strong@123",
        }
        form = CustomUserCreationForm(data=form_data)
        self.assertTrue(form.is_valid())
        user = form.save()
        self.assertEqual(user.username, "formuser")
        self.assertEqual(user.email, "formuser@example.com")

    def test_form_missing_fields(self):
        """Form should be invalid if required fields are missing"""
        form_data = {
            "username": "incomplete",
            # email missing
            "gender": "F",
            "phone_number": "0799999999",
            "password1": "Weak123!",
            "password2": "Weak123!",
        }
        form = CustomUserCreationForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_form_password_mismatch(self):
        """Form should be invalid if passwords don't match"""
        form_data = {
            "username": "badpass",
            "email": "badpass@example.com",
            "gender": "M",
            "phone_number": "0711111111",
            "password1": "Strong@123",
            "password2": "Mismatch@123",
        }
        form = CustomUserCreationForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn("password2", form.errors)
