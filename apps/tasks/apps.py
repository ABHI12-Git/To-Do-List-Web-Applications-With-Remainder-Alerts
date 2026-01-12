# apps/tasks/apps.py (ready signal registration)
from django.apps import AppConfig

class TasksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.tasks'

    def ready(self):
        from . import signals  # noqa
