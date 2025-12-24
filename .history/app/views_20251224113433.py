from django.shortcuts import render
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from app.models import CourseRegistration

def register1(request):
    return render(request, "register.html")

@csrf_exempt
def register(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            CourseRegistration.objects.create(
                name=data.get("name"),
                email=data.get("email"),
                course=data.get("course"),
                phone=data.get("phone")
            )

            return JsonResponse({
                "status": "success",
                "message": "Registration successful"
            }, status=201)

        except Exception as e:
            return JsonResponse({
                "status": "error",
                "message": str(e)
            }, status=500)

    return JsonResponse({
        "status": "error",
        "message": "Only POST method allowed"
    }, status=405)
