
# from django.db import models
# from django.contrib.auth.models import User
# # print("TASK MODELS LOADED")


# class Task(models.Model):
#     class Priority(models.TextChoices):
#         HIGH = 'HIGH', 'HIGH'
#         MEDIUM = 'MEDIUM', 'MEDIUM'
#         LOW = 'LOW', 'LOW'

#     owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
#     title = models.CharField(max_length=255)
#     description = models.TextField(blank=True)
#     due_date = models.DateTimeField(null=True, blank=True)
#     is_completed = models.BooleanField(default=False)
#     priority = models.CharField(max_length=10, choices=Priority.choices, default=Priority.MEDIUM)
#     reminder_at = models.DateTimeField(null=True, blank=True)
#     reminders_enabled = models.BooleanField(default=True)
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     class Meta:
#         ordering = ['-created_at']

#     def __str__(self):
#         return f'{self.title} ({self.owner})'
    
# class TaskCategory(models.Model):
#     name = models.CharField(max_length=100)
#     owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')

#     def __str__(self):
#         return f'{self.name} ({self.owner})'
#     print("CLASSES:", dir())

from django.db import models
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=50)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    priority = models.CharField(max_length=10, default="MEDIUM")
    due_date = models.DateTimeField(blank=True, null=True)
    reminder_at = models.DateTimeField(blank=True, null=True)
    reminders_enabled = models.BooleanField(default=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    