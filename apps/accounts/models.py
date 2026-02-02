# from django.contrib.auth.models import AbstractUser
# from django.db import models


# class User(AbstractUser):
#     email = models.EmailField(unique=True)

#     is_verified = models.BooleanField(default=False)

#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)

#     def __str__(self):
#         return self.username
# from django.contrib.auth.models import AbstractUser
# from django.db import models

# class User(AbstractUser):
#     phone = models.CharField(max_length=15, blank=True, null=True)

#     def __str__(self):
#         return self.username
# from django.conf import settings
# from django.db import models


# class Profile(models.Model):
#     user = models.OneToOneField(
#         settings.AUTH_USER_MODEL,
#         on_delete=models.CASCADE,
#         related_name="profile"
#     )

#     phone = models.CharField(max_length=15, blank=True, null=True)
#     address = models.TextField(blank=True, null=True)

#     def __str__(self):
#         return self.user.username
# class User(models.Model):
#     pass
from django.conf import settings
from django.db import models
from django.contrib.auth.models import User

class AccountUser(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="account_record"
    )

    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username
class UserSetting(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email_reminders = models.BooleanField(default=True)
    push_notifications = models.BooleanField(default=True)
    timezone = models.CharField(max_length=50, default="Asia/Kolkata")

    def __str__(self):
        return self.user.username

