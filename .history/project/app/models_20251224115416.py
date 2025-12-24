from django.db import models

# Create your models here.
from django.db import models

class CourseRegistration(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100, unique=True)  # ✅ added max_length
    course = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    registered_at = models.DateTimeField(auto_now_add=True)
