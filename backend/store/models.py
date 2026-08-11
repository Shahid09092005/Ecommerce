from django.db import models
from django.contrib.auth.models import User

# Simple rule:
# •	If you mostly query Student → Department: Don’t use ‘related_name’
# •	If you frequently query Department → Students: use ‘related_name’


class Category(models.Model): 
    #models.Model is the base class provided by Django for creating database models.
    category_name = models.CharField(max_length=100,unique=True)
    category_slug = models.SlugField(unique=True) #A slug is a URL-friendly version of text.
    def __str__(self):
        return self.category_name
class Product(models.Model):
    product_category = models.ForeignKey(Category,related_name='products',on_delete=models.CASCADE)
    product_name = models.CharField(max_length=200)
    product_description = models.TextField(blank=True)
    product_price =  models.DecimalField(max_digits=5,decimal_places=2)
    product_image = models.ImageField(upload_to='poducts/',blank=True,null=True)
    product_created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.product_name
class UserProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE) # map to build in User
    user_gmail = models.CharField(max_length=15,unique=True)
    user_address = models.CharField(max_length=20,blank=True)
    def __str__(self):
        return self.user.username
class Order(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    order_create_at = models.DateTimeField(auto_now_add=True)
    order_total_amount = models.DecimalField(max_digits=10,decimal_places=3)
    def __str__(self):
        return f"Order id {self.id}"
        # id automatically created with each models
class OrderItem(models.Model):
    orderItem_order = models.ForeignKey(Order,related_name='items', on_delete=models.CASCADE)
    orderItem_product = models.ForeignKey(Product,on_delete=models.CASCADE)
    orderItem_quantity = models.PositiveIntegerField(default=1)
    orderItem_total_amount = models.DecimalField(max_digits=10,decimal_places=3)
    def __str__(self):
        return f"{self.orderItem_quantity} x {self.orderItem_product.product_name}"
     
    
