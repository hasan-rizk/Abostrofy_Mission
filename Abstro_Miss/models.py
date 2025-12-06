from django.db import models
from django.contrib.auth.models import AbstractUser , Group , Permission


class User(AbstractUser):
    number = models.CharField(max_length=20,unique=True)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.username

class Role(models.Model):

    role_name = models.CharField(max_length=50,unique=True)

    def __str__(self):
        return self.role_name

class UserProfile(models.Model):
    user = models.OneToOneField(User,null=True,on_delete=models.CASCADE)
    roles = models.ManyToManyField(Role)

    def __str__(self):
        return self.user.username