# apps/tasks/tests/test_tasks.py
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase

class TaskTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='u1', password='Passw0rd!')
        login = self.client.post(reverse('login'), {'username': 'u1', 'password': 'Passw0rd!'}).data
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login['access']}")

    def test_crud_and_toggle(self):
        # Create
        r = self.client.post('/api/tasks/', {'title': 'Task A', 'description': 'desc'})
        self.assertEqual(r.status_code, 201)
        tid = r.data['id']
        # List
        r = self.client.get('/api/tasks/')
        self.assertEqual(r.status_code, 200)
        # Toggle
        r = self.client.post(f'/api/tasks/{tid}/toggle-complete/')
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.data['is_completed'])
        # Update
        r = self.client.patch(f'/api/tasks/{tid}/', {'priority': 'HIGH'})
        self.assertEqual(r.status_code, 200)
        # Delete
        r = self.client.delete(f'/api/tasks/{tid}/')
        self.assertEqual(r.status_code, 204)
