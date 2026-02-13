from django.db import models
from django.contrib.auth.models import AbstractUser 
# Create your models here.

class User(AbstractUser):
    is_online = models.BooleanField(default=False)
    last_seen = models.DateTimeField(null=True, blank=True) 
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)