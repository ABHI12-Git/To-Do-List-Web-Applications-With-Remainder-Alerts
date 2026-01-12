# apps/tasks/admin.py
from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'owner', 'priority', 'is_completed', 'due_date', 'reminder_at', 'reminders_enabled')
    list_filter = ('priority', 'is_completed', 'owner')
    search_fields = ('title', 'description')
