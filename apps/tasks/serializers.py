# apps/tasks/serializers.py
from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'due_date', 'is_completed',
            'priority', 'reminder_at', 'reminders_enabled', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'is_completed', 'created_at', 'updated_at']

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)

class TaskDetailSerializer(TaskSerializer):
    class Meta(TaskSerializer.Meta):
        read_only_fields = TaskSerializer.Meta.read_only_fields + ['owner']
