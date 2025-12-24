from django.db import models

# Create your models here.

class CourseRegistration(models.model):
    name = models.CharField(max_length=100)
    email = models.CharField(unique=True)
    course = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    registered_at = models.DateTimeField(auto_now_add=True)
