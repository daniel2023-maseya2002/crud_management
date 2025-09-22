from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Person

# Register your models here.

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ("username", "email", "first_name", "last_name", "gender", "birthday", "phone_number", "address")

admin.site.register(CustomUser, CustomUserAdmin)

class PersonAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "owner", "created_at")
    search_fields = ("first_name", "last_name", "email", "phone")
