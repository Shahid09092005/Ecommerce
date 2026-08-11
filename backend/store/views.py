from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def Home(request):
    data = {
        "message": "Backend successful connected with the frontend and welcome to store" }
    return JsonResponse(data)