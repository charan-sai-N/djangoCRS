from django.db import models

# Create your models here.

class CourseRegistration(models.model):
    name = models.CharField(max_length=100)