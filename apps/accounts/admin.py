
# from django.contrib import admin
# from django.contrib.auth.models import User

# admin.site.unregister(User)
# admin.site.register(User)

# from django.contrib import admin
# from .models import Profile


# @admin.register(Profile)
# class ProfileAdmin(admin.ModelAdmin):
#     list_display = ("id", "user", "phone")
#     search_fields = ("user__username", "user__email", "phone")
from django.contrib import admin
from .models import AccountUser

admin.site.register(AccountUser)
