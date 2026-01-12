
from django.db.models import Q
from .models import Task

def user_tasks_qs(user):
    return Task.objects.filter(owner=user)

def search_tasks(qs, query):
    if query:
        qs = qs.filter(Q(title__icontains=query) | Q(description__icontains=query))
    return qs
