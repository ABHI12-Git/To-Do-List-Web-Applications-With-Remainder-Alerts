# apps/notifications/tests/test_notifications.py
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from django.utils import timezone
from apps.tasks.models import Task
from apps.notifications.models import Notification
from apps.notifications.tasks import dispatch_due_notifications

class NotificationTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='u1', password='Passw0rd!')
        login = self.client.post(reverse('login'), {'username': 'u1', 'password': 'Passw0rd!'}).data
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login['access']}")

    def test_in_app_notification_flow(self):
        t = Task.objects.create(owner=self.user, title='T', reminder_at=timezone.now(), reminders_enabled=True)
        Notification.objects.create(user=self.user, task=t, type='REMINDER', message='Reminder', scheduled_for=timezone.now())
        dispatch_due_notifications()  # run synchronously
        r = self.client.get('/api/notifications/')
        self.assertEqual(r.status_code, 200)
        self.assertGreaterEqual(len(r.data['results']), 1)
        ids = [n['id'] for n in r.data['results']]
        r2 = self.client.post('/api/notifications/mark-read/', {'ids': ids}, format='json')
        self.assertEqual(r2.status_code, 200)
        r3 = self.client.get('/api/notifications/unread-count/')
        self.assertEqual(r3.status_code, 200)
        self.assertEqual(r3.data['unread'], 0)
