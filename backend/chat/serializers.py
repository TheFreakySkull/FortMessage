from re import L
from restframework.serailzers import ModelSerializer
from django.auth.models import User

from .models import DirectChat, Message, UserKeyBundle

class UserKeyBundleSerializer(ModelSerializer):
    class Meta:
        model = UserKeyBundle
        fields = ['user']

class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['profile']

class MessageSerializer(ModelSerializer):
    class Meta:
        model = Message
        fields = ['user_from', 'date', 'body', 'is_read']

class ChatSerializer(ModelSerializer):
    class Meta:
        model = DirectChat
        fields = ['id', 'messages', 'users']


