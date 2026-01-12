import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'To-Do-List-Web-Applications-With-Remainder-Alerts.settings')
import django
django.setup()
from django.conf import settings
print(settings.DATABASES)
