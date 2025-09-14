from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Profile, Invite
from chat.models import UserKeyBundle, DirectChat

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {
            'password': {
                'write_only': True,
                'style': {'input_type': 'password'}
            }
        }

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        Profile.objects.create(user=user)
        return user

class InviteSerializer(serializers.ModelSerializer):
    public_key = serializers.CharField(write_only=True)
    private_key = serializers.CharField(write_only=True)

    def create(self, validated_data):
        from_user = validated_data['from_user']
        to_user = validated_data['to_user']
        user_key_bundle = UserKeyBundle.objects.create(
            user=from_user,
            public_key=validated_data['public_key'],
            private_key=validated_data['private_key']
        )

        chat = DirectChat.objects.create()
        chat.users.add(user_key_bundle)
        return Invite.objects.create(from_user=from_user, to_user=to_user, chat=chat)
    
    class Meta:
        model = Invite
        fields = ['id','from_user', 'to_user', 'public_key', 'private_key']
        extra_kwargs ={
            'id': {'read_only': True},
            'public_key': {'write_only': True, 'required': True},
            'private_key': {'write_only': True, 'required': True},
            'from_user':{'read_only': True},
        }


class UserKeyBundleSerializer(serializers.Serializer):
    public_key = serializers.CharField(max_length=150)
    private_key = serializers.CharField(max_length=150)
