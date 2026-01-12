# apps/notifications/admin.py
from django.contrib import admin
from .models import Notification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'type', 'status', 'scheduled_for', 'sent_at', 'is_read')
    list_filter = ('type', 'status', 'is_read', 'user')
    search_fields = ('message',)
