from django.contrib import admin

# Register your models here.
from .models import Category,Product,UserProfile,Order,OrderItem
admin.site.register([Category,Product,UserProfile,Order,OrderItem])