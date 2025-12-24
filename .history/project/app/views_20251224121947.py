

from django.shortcuts import render
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from app.models import CourseRegistration

def register1(request):
    return render(request, "register.html")

@csrf_exempt
def register(request):
    try:
        if request.method == "POST":
            data = json.loads(request.body)

            CourseRegistration.objects.create(
                name=data.get("name"),
                email=data.get("email"),
                course=data.get("course"),
                phone=data.get("phone")
            )

            return JsonResponse(
                {"status": "success", "message": "Registration successful"},
                status=201
            )

        return JsonResponse(
            {"status": "unsuccessful", "message": "Invalid request"},
            status=405
        )

    except Exception as e:
        return JsonResponse(
            {"statuscode": 500, "message": str(e)}
        )


def registration_details(request):
    try:
        if request.method == 'GET':
            result = list(CourseRegistration.objects.values())
            print(result)
            if len(result) == 0:
                msg = "No results found"
            else:
                msg = "Data retrieved successfully"
            return JsonResponse({
                "status": "success",
                "message": msg,
                "data": result,
                "total_records": len(result)  # remove '=' inside key
            })
        return JsonResponse({"status": "failure", "message": "Only GET method allowed"})
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)})

