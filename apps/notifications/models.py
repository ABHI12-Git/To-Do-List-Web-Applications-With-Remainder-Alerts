# apps/notifications/models.py
from django.db import models
from django.contrib.auth.models import User
from apps.tasks.models import Task

class Notification(models.Model):
    class Type(models.TextChoices):
        REMINDER = 'REMINDER', 'REMINDER'

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'PENDING'
        SENT = 'SENT', 'SENT'
        FAILED = 'FAILED', 'FAILED'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    task = models.ForeignKey(Task, on_delete=models.SET_NULL, null=True, blank=True, related_name='notifications')
    type = models.CharField(max_length=20, choices=Type.choices, default=Type.REMINDER)
    message = models.CharField(max_length=255)
    scheduled_for = models.DateTimeField()
    sent_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    is_read = models.BooleanField(default=False)
    meta = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.type} - {self.user} - {self.status}'
