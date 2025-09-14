from django.db import models
from api.models import Profile
from django.contrib.auth.models import User

class UserKeyBundle(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    public_key = models.CharField(null=False)
    private_key = models.CharField(null=False)
    
    def __str__(self):
        return f'{self.user.username} KeyBundle, id:{self.id}'


class UserGroupKeyBundle(UserKeyBundle):
    encrypted_group_key = models.CharField(null=False)
    
class Message(models.Model):
    user_from = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    encrypted_for = models.ForeignKey(User, on_delete=models.CASCADE, related_name='incoming_messages')
    date = models.DateTimeField(auto_now_add=True)
    body = models.TextField(max_length=500, null=False)
    is_read = models.BooleanField(default=False)

class Chat(models.Model):
    messages = models.ManyToManyField(Message, null=True)
    active = models.BooleanField(default=False)

    def __str__(self):
       return f'{self.__class__.__name__} id:{self.id}'

    class Meta:
        abstract = True
    
class DirectChat(Chat):
    users = models.ManyToManyField(UserKeyBundle,related_name='chats')
    def __str__(self):
        return f'DirectChat id:{self.id}'
class GroupChat(Chat):
    users = models.ForeignKey(UserGroupKeyBundle, related_name='groups', on_delete=models.CASCADE)
