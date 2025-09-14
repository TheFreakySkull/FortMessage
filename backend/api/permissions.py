from rest_framework.permissions import BasePermission

class IsInviteBelongs(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.to_user == request.user
