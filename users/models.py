from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

class CustomUser(AbstractUser):
    # AbstractUser already has username, first_name, last_name, email, password
    # We add extra fields:
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]

    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    birthday = models.DateField(null=True, blank=True)
    address = models.CharField(max_length=255, blank=True, null=True)  # ✅ fixed
    phone_number = models.CharField(max_length=15, unique=True)

    # password rule
    password_validator = RegexValidator(
        regex=r'^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$',
        message="Password must be at least 8 characters long, include a letter, a number, and a special character."
    )

    def __str__(self):
        return f"{self.username} ({self.email})"
