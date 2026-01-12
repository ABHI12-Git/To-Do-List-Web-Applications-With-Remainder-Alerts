# scripts/seed_data.py
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.local')
django.setup()

from django.contrib.auth.models import User
from apps.tasks.models import Task

def run():
    u, _ = User.objects.get_or_create(username='demo', defaults={'email': 'demo@example.com'})
    u.set_password('Passw0rd!')
    u.save()
    Task.objects.get_or_create(owner=u, title='Sample Task', description='Seeded', priority='MEDIUM')

if __name__ == '__main__':
    run()
    print('Seed complete')
