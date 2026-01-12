# apps/notifications/serializers.py
from rest_framework import serializers
from .models import Notification

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            'id', 'user', 'task', 'type', 'message',
            'scheduled_for', 'sent_at', 'status', 'is_read', 'meta', 'created_at'
        ]
        read_only_fields = ['id', 'user', 'type', 'message', 'scheduled_for', 'sent_at', 'status', 'created_at']

class NotificationUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['is_read']
