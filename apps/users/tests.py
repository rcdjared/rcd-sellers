from django.contrib.auth import authenticate, get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.users.mixins import SellerRequiredMixin


class UserAndAuthenticationTests(TestCase):
    def setUp(self):
        self.User = get_user_model()

    def test_create_user_normalizes_email_and_defaults_to_seller(self):
        user = self.User.objects.create_user(
            "Seller@Example.com",
            "test-password",
            full_name="Seller One",
        )
        self.assertEqual(user.email, "seller@example.com")
        self.assertEqual(user.role, "seller")

    def test_email_backend_authenticate_is_case_insensitive(self):
        user = self.User.objects.create_user(
            "Seller@Example.com",
            "test-password",
            full_name="Seller One",
        )
        authenticated = authenticate(
            username="seller@example.com",
            password="test-password",
        )
        self.assertEqual(authenticated, user)

    def test_seller_mixin_rejects_admin(self):
        mixin = SellerRequiredMixin()
        class Request:
            pass
        request = Request()
        request.user = self.User.objects.create_user(
            "admin@example.com",
            "test-password",
            full_name="Admin One",
            role="admin",
        )
        mixin.request = request
        self.assertFalse(mixin.test_func())

    def test_login_and_home_routes(self):
        user = self.User.objects.create_user(
            "seller@example.com",
            "test-password",
            full_name="Seller One",
        )
        response = self.client.post(
            reverse("users:login"),
            {"username": "seller@example.com", "password": "test-password"},
        )
        self.assertRedirects(response, reverse("home"))
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Foundation ready")
        self.assertContains(response, user.full_name)
