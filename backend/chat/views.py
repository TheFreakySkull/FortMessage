from django.shortcuts import render
from restframework import generics
from restframework.permissions import IsAuthenticated
from .models import DirectChat

class ChatList(generics.ListAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return DirectChat.objects.filter(users__user=self.request.user)

