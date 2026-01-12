# apps/tasks/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Task
from apps.notifications.services import schedule_reminder

@receiver(post_save, sender=Task)
def schedule_task_reminder(sender, instance: Task, created, **kwargs):
    # Simple rule: schedule when reminder_at is set and enabled.
    if instance.reminders_enabled and instance.reminder_at:
        schedule_reminder(instance)
