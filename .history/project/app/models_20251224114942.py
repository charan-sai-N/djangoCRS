from django.db import models

# Create your models here.
from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from basic.models import CourseRegistration