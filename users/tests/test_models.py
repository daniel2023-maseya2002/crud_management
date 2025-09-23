from django.test import TestCase
from django.contrib.auth import get_user_model
from users.models import Person

User = get_user_model()

class CustomUserModelTests(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(
            username="testuser",
            email="testuser@example.com",
            password="testpass123"
        )
        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "testuser@example.com")
        self.assertTrue(user.check_password("testpass123"))

    def test_create_superuser(self):
        admin_user = User.objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="adminpass123"
        )
        self.assertEqual(admin_user.username, "admin")
        self.assertEqual(admin_user.email, "admin@example.com")
        self.assertTrue(admin_user.is_superuser)
        self.assertTrue(admin_user.is_staff)


class PersonModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="owneruser",
            email="owner@example.com",
            password="testpass123"
        )
        self.person = Person.objects.create(
            first_name="John",
            last_name="Doe",
            email="johndoe@example.com",
            phone="1234567890",
            bio="Test bio",
            owner=self.user
        )

    def test_create_person(self):
        self.assertEqual(self.person.first_name, "John")
        self.assertEqual(self.person.last_name, "Doe")
        self.assertEqual(self.person.owner.username, "owneruser")
