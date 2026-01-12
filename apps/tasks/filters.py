# apps/tasks/filters.py
import django_filters
from .models import Task

class TaskFilter(django_filters.FilterSet):
    status = django_filters.BooleanFilter(field_name='is_completed')
    priority = django_filters.MultipleChoiceFilter(choices=Task.Priority.choices)
    due_before = django_filters.IsoDateTimeFilter(field_name='due_date', lookup_expr='lte')
    due_after = django_filters.IsoDateTimeFilter(field_name='due_date', lookup_expr='gte')

    class Meta:
        model = Task
        fields = ['status', 'priority']
