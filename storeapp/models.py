from django.db import models
from django.db.models import CASCADE
from django.urls import reverse


# Create your models here.

class Category(models.Model):
    name=models.CharField(max_length=200,unique=True)
    image=models.ImageField(upload_to='images')
    slug=models.CharField(max_length=200,unique=True)
    description = models.TextField(default='',blank=True)

    def __str__(self):
        return self.name

    def get_url(self):
        return reverse('ct_prod',args=[self.slug])

class Product(models.Model):
    name=models.CharField(max_length=200,unique=True)
    slug=models.CharField(max_length=200,unique=True)
    image=models.ImageField(upload_to='images')
    description=models.TextField()
    cat=models.ForeignKey(Category,on_delete=CASCADE)
    available = models.BooleanField(default=True)
    price = models.IntegerField(default=0)


    def __str__(self):
        return self.name

    def get_url(self):
        return reverse('detail',args=[self.cat.slug,self.slug])

class SizeVarient(models.Model):
    size_choices = [
        ('XS', 'Extra Small'),
        ('S', 'Small'),
        ('M', 'Medium'),
        ('L', 'Large'),
        ('XL', 'Extra Large'),
        ('XXL', 'Double Extra Large'),
    ]
    product = models.ForeignKey(Product, on_delete=CASCADE, related_name='size')
    stock = models.IntegerField()
    colour = models.CharField(max_length=100, blank=True, null=True)
    sizes = models.CharField(max_length=60, choices=size_choices)
    image=models.ImageField(upload_to='colourvarients',default='')


    def __str__(self):
        return f"{self.product.name} - {self.sizes} - {self.colour}"  # FIXED

