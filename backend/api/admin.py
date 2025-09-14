from django.contrib import admin
from .models import Invite, Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    pass

@admin.register(Invite)
class InviteAdmin(admin.ModelAdmin):
    pass
