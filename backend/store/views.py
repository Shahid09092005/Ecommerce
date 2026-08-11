from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import ProductSerializer,CategorySerializer
from .models import Product,Category


def Home(request):
    data = {
        "message": "Backend successful connected with the frontend and welcome to store" }
    return JsonResponse(data) # this is build in JsonResponse by django
@api_view(["GET"]) # it stats the end points means user only get the details and if post then reject
def get_product(request):
    products = Product.objects.all()
    searilizer = ProductSerializer(products,many=True)
    return Response(searilizer.data) # Searilizer's response build by rest_frameword
    
@api_view(["GET"])
def get_category(request):
    categories = Category.objects.all()
    searilizer = CategorySerializer(categories,many=True)
    return Response(searilizer.data)
        