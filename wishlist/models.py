from django.db import models
from django.contrib.auth.models import User
from storeapp.models import Product

# Create your models here.

class Wishlist(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    added_on=models.DateField(auto_now_add=True)