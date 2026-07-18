from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class CustomUser(AbstractUser):
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=14)
    birth_date = models.DateField()
    profile_image = models.ImageField(upload_to="profile_images/", blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.username
