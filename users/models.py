from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.conf import settings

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

class Person(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE,
                              related_name="people")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"