# apps/notifications/services.py
from django.utils import timezone
from apps.notifications.models import Notification
from apps.tasks.models import Task

def schedule_reminder(task: Task):
    if not task.reminders_enabled or not task.reminder_at:
        return None
    message = f"Reminder: '{task.title}' is due at {task.due_date}" if task.due_date else f"Reminder: '{task.title}'"
    notif = Notification.objects.create(
        user=task.owner,
        task=task,
        type=Notification.Type.REMINDER,
        message=message,
        scheduled_for=task.reminder_at,
        status=Notification.Status.PENDING,
    )
    return notif

def mark_sent(notification: Notification):
    notification.status = Notification.Status.SENT
    notification.sent_at = timezone.now()
    notification.save(update_fields=['status', 'sent_at'])

def mark_failed(notification: Notification, reason: str = ''):
    notification.status = Notification.Status.FAILED
    notification.meta = {'error': reason}
    notification.save(update_fields=['status', 'meta'])
