from django.contrib import admin
from . import models

@admin.register(models.DirectChat)
class DirectChatAdmin(admin.ModelAdmin):
    pass

@admin.register(models.UserKeyBundle)
class UserKeyBundleAdmin(admin.ModelAdmin):
    pass

