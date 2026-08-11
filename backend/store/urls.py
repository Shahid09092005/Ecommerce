from django.urls import path
from .views import Home,get_category,get_product


urlpatterns = [
    path('',Home),
    path('product' ,get_product),
    path("category",get_category),

]