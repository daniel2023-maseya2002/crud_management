from django.test import TestCase
from django.contrib.auth import get_user_model
from users.models import Person

User = get_user_model()


class CustomUserModelTests(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(
            username="viewuser",
            email="viewuser@example.com",
            password="viewpass123"
        )
        self.assertEqual(user.username, "viewuser")
        self.assertEqual(user.email, "viewuser@example.com")
        self.assertTrue(user.check_password("viewpass123"))

    def test_create_superuser(self):
        admin_user = User.objects.create_superuser(
            username="viewadmin",
            email="viewadmin@example.com",
            password="adminpass123"
        )
        self.assertEqual(admin_user.username, "viewadmin")
        self.assertEqual(admin_user.email, "viewadmin@example.com")
        self.assertTrue(admin_user.is_superuser)
        self.assertTrue(admin_user.is_staff)


class PersonModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="viewowner",
            email="owner@example.com",
            password="testpass123"
        )
        self.person = Person.objects.create(
            first_name="Alice",
            last_name="Smith",
            email="alice@example.com",
            phone="9876543210",
            bio="Another test bio",
            owner=self.user
        )

    def test_create_person(self):
        self.assertEqual(self.person.first_name, "Alice")
        self.assertEqual(self.person.last_name, "Smith")
        self.assertEqual(self.person.owner.username, "viewowner")
