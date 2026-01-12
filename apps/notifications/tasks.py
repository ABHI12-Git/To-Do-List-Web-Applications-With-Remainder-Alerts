# apps/notifications/tasks.py
from celery import shared_task
from django.utils import timezone
from apps.notifications.models import Notification
from apps.notifications.services import mark_sent, mark_failed

@shared_task
def dispatch_due_notifications():
    now = timezone.now()
    due = Notification.objects.filter(status=Notification.Status.PENDING, scheduled_for__lte=now)
    for notif in due:
        try:
            # In-app notification: simply mark as sent; delivery is via API retrieval
            mark_sent(notif)
        except Exception as e:
            mark_failed(notif, reason=str(e))
