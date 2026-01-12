# apps/accounts/tests/test_auth.py
from django.urls import reverse
from rest_framework.test import APITestCase

class AuthTests(APITestCase):
    def test_register_and_login(self):
        r = self.client.post(reverse('register'), {'username': 'u1', 'email': 'u1@example.com', 'password': 'Passw0rd!'})
        self.assertEqual(r.status_code, 201)
        r2 = self.client.post(reverse('login'), {'username': 'u1', 'password': 'Passw0rd!'})
        self.assertEqual(r2.status_code, 200)
        self.assertIn('access', r2.data)
