from django.contrib.auth.models import User
from django.shortcuts import render
from rest_framework.generics import CreateAPIView, DestroyAPIView
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import viewsets
from rest_framework import status
from rest_framework.response import Response
from chat.models import Chat, UserKeyBundle
from .models import Profile, Invite
from .serializers import UserSerializer, InviteSerializer, UserKeyBundleSerializer
from .permissions import IsInviteBelongs

class Register(CreateAPIView):
    serializer_class = UserSerializer
    model = User
    permission_classes = [AllowAny]

class InviteViewSet(viewsets.ModelViewSet):
    model = Invite
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'accept':
            return UserKeyBundleSerializer
        return InviteSerializer
    
    def perform_create(self, serializer):
        serializer.save(from_user=self.request.user)

    def get_queryset(self):
        return Invite.objects.filter(to_user=self.request.user)

    @action(detail=True, methods=['POST'], permission_classes=[IsAuthenticated, IsInviteBelongs])
    def accept(self, request, pk):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        validated_data = serializer.validated_data

        userkeybundle = UserKeyBundle.objects.create(user=request.user.profile, **validated_data)
        invite = Invite.objects.get(id=pk)
        chat = invite.chat
        chat.users.add(userkeybundle)

        invite.delete()
        return Response({'Accepted': 'succesfully'}, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['POST'], permission_classes=[IsAuthenticated, IsInviteBelongs])
    def decline(self, request, pk):
        invite = Invite.objects.get(id=pk)
        chat = invite.chat
        chat.users.clear()
        chat.delete()
        invite.delete()

        return Response({'Declined':'succesfully'}, status=status.HTTP_200_OK)
        
        
