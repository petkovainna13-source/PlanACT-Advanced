from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class User(AbstractUser):
    profile_pic = models.ImageField(upload_to='profile_pics',blank=True)
    biography = models.TextField(max_length=1000, blank=True)
    location = models.CharField(max_length=50,blank=True)