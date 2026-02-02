# # apps/tasks/serializers.py
# from rest_framework import serializers
# from .models import TaskCategory, Task

# class TaskSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Task
#         fields = [
#             'id', 'title', 'description', 'due_date', 'is_completed',
#             'priority', 'reminder_at', 'reminders_enabled', 'created_at', 'updated_at'
#         ]
#         read_only_fields = ['id', 'is_completed', 'created_at', 'updated_at']

#     def create(self, validated_data):
#         validated_data['owner'] = self.context['request'].user
#         return super().create(validated_data)
#     def update(self, instance, validated_data):
#         return super().update(instance, validated_data)
#     def validate_due_date(self, value):
#         if value and value < self.context['request'].data.get('created_at', None):
#             raise serializers.ValidationError("Due date cannot be in the past.")
#         return value
#     def validate_reminder_at(self, value):
#         if value and value < self.context['request'].data.get('created_at', None):
#             raise serializers.ValidationError("Reminder date cannot be in the past.")
#         return value
#     def validate(self, data):
#         due_date = data.get('due_date')
#         reminder_at = data.get('reminder_at')
#         if reminder_at and due_date and reminder_at > due_date:
#             raise serializers.ValidationError("Reminder date cannot be after due date.")
#         return data
#     defaults = {
#         'priority': Task.Priority.MEDIUM,
#         'reminders_enabled': True,
#     }
#     def delete(self):
#         instance = self.instance
#         instance.delete()
#         return instance

# class TaskDetailSerializer(TaskSerializer):
#     class Meta(TaskSerializer.Meta):
#         read_only_fields = TaskSerializer.Meta.read_only_fields + ['owner']



# class CategorySerializer(serializers.ModelSerializer):
#     class Meta:
#         model = TaskCategory
#         fields = ['id', 'name', 'owner']
#         read_only_fields = ['id', 'owner']

#     def create(self, validated_data):
#         validated_data['owner'] = self.context['request'].user
#         return super().create(validated_data)

from rest_framework import serializers
from .models import Task, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name' ]

class TaskSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), write_only=True, source='category'
    )

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'due_date',
            'completed', 'priority', 'reminder_at',
            'reminders_enabled', 'created_at', 'updated_at',
            'category', 'category_id'
        ]

    def create(self, validated_data):
        user = self.context['request'].user
        return Task.objects.create(owner=user, **validated_data)
    
