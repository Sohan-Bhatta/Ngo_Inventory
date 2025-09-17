from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

# # Create your models here.

class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", 'Admin'
        VOLUNTREE = "VOLUNTREE", 'Voluntree'
        DONOR = "DONOR", 'Donor'

    
    address = models.TextField(blank=True, null=True)
    role = models.CharField(max_length=50, choices=Role.choices, default=Role.ADMIN)

