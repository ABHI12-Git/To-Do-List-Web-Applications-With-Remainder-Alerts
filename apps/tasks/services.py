# apps/tasks/services.py
from django.utils import timezone
from .models import Task

def toggle_complete(task: Task):
    task.is_completed = not task.is_completed
    task.save(update_fields=['is_completed', 'updated_at'])
    return task

def set_reminder(task: Task, reminder_at):
    task.reminder_at = reminder_at
    task.save(update_fields=['reminder_at', 'updated_at'])
    return task

def disable_reminders(task: Task):
    task.reminders_enabled = False
    task.save(update_fields=['reminders_enabled', 'updated_at'])
    return task
