
from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    class Priority(models.TextChoices):
        HIGH = 'HIGH', 'HIGH'
        MEDIUM = 'MEDIUM', 'MEDIUM'
        LOW = 'LOW', 'LOW'

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    priority = models.CharField(max_length=10, choices=Priority.choices, default=Priority.MEDIUM)
    reminder_at = models.DateTimeField(null=True, blank=True)
    reminders_enabled = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} ({self.owner})'
