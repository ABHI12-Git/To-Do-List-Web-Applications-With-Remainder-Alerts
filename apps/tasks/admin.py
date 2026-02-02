# apps/tasks/admin.py
# from django.contrib import admin
# from .models import Task

# @admin.register(Task)
# class TaskAdmin(admin.ModelAdmin):
#     list_display = ('id', 'title', 'owner', 'priority', 'is_completed', 'due_date', 'reminder_at', 'reminders_enabled')
#     list_filter = ('priority', 'is_completed', 'owner')
#     search_fields = ('title', 'description')



# from .models import Category

# admin.site.register(Category)





from django.contrib import admin
from .models import Task, Category

class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'due_date', 'priority', 'completed']
    list_filter = ['priority', 'completed']

admin.site.register(Task, TaskAdmin)
admin.site.register(Category)
