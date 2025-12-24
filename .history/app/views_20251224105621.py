from django.shortcuts import render

# Create your views here.
def register(request):
    try:
        if request.method == 'POST':
            data = json.loads(request.body)