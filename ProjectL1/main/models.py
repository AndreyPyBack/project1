from django.db import models

class Category(models.Model):
    name_category = models.CharField(max_length=40)

class Car(models.Model):
    category = models.ManyToManyField(Category,related_name='cars')
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=255)
    info = models.TextField()