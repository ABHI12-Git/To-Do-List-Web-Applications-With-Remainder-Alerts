from .base import *

DEBUG = False

# Add your real production domains here
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "yourdomain.com,www.yourdomain.com").split(",")

# Optional: tighten security for production
CORS_ALLOW_ALL_ORIGINS = False
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
