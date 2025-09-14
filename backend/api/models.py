from django.db import models
from django.contrib.auth.models import User
from chat.models import DirectChat

class Profile(models.Model):
    user = models.OneToOneField(User, null=False, on_delete=models.CASCADE)
    nickname = models.CharField(blank=True, default='', unique=True, max_length=15)
    image = models.ImageField(upload_to='media', blank=True)
    description = models.TextField(max_length=40, blank=True, null=True)
    
    def save(self, *args, **kwargs):
        if not self.nickname:
            self.nickname = self.user.username
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nickname

class Invite(models.Model):
    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_invites')
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recieved_invites')
    chat = models.ForeignKey(DirectChat, on_delete=models.CASCADE)




