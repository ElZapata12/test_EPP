from django.contrib.auth.models import AbstractUser
from django.contrib.postgres.fields import ArrayField
from django.db import models

# Create your models here.

class User(AbstractUser):
    tensor_faces = ArrayField(ArrayField(models.FloatField(),size=128),null=True,size=100)
    pass