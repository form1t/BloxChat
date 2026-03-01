from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import os

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=500, blank=True)
    avatar = models.CharField(max_length=255, blank=True)
    friends = models.ManyToManyField(User, related_name='friends', blank=True)

    def __str__(self):
        return self.user.username

class Message(models.Model):
    name = models.CharField(max_length=100, blank=True)
    participants = models.ManyToManyField(User, related_name='chats')
    created_at = models.DateTimeField(auto_now_add=True)
    avatar = models.CharField(max_length=255, blank=True)
    #author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def str(self):
        return self.name if self.name else f"Chat {self.id}"





# Модель статьи
class Post(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField()
    image_url= models.CharField(max_length=10000)
    created_date = models.DateTimeField(default=timezone.now)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    def str(self):
        return self.title



class ChatMessage(models.Model):
    chat = models.ForeignKey(Message, related_name='messages', on_delete=models.CASCADE)
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def str(self):
        return f"{self.sender.username}: {self.text[:20]}"