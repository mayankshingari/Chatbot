from django.db import models

# Create your models here.
class BotModel(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.IntegerField()
    city=models.CharField(max_length=100)
    created_at=models.CharField(max_length=100)
    updated_at=models.CharField(max_length=100)

