from django.db import models
# from user.models import CustomUser
# Create your models here.


class Ngo(models.Model):
    name_ngo = models.CharField(max_length=250)
    description = models.TextField(null=True, blank=True)
    location = models.TextField(null=True, blank=True)
    approved = models.BooleanField(default=False)
    # admin = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="ngo_admin")


    def __str__(self):
        return f'{self.name_ngo}'




