

from django.shortcuts import render, get_object_or_404
from .models import *
from django.db.models import Q

# Create your views here.
def home(request):
    category = Category.objects.all()
    product=Product.objects.all().filter(available=True)
    return render(request, 'index.html', {'all_category': category,'all_product':product})

def shop(request):
    all_product=Product.objects.all().filter(available=True)
    return render(request,'shop.html',{'all_product':all_product})

def product(request, c_slug=None):
    if c_slug:
        c_page = get_object_or_404(Category, slug=c_slug)
        products = Product.objects.filter(cat=c_page, available=True)
    else:
        products = Product.objects.filter(available=True)
    category = Category.objects.all()
    return render(request, 'allproduct.html', {
        'product': products,
        'category': category
    })

def prod_detail(request,c_slug,p_slug):
    try:
        prodct = get_object_or_404(Product, cat__slug=c_slug, slug=p_slug)
        size=SizeVarient.objects.all().filter(product=prodct)
    except Exception as e:
        raise e
    return render(request,'product.html',{'product':prodct,'varient':size})

def searching(request):
    if 'q' in request.GET:
        query=request.GET.get('q')
        prod=Product.objects.all().filter(Q(name__contains=query)| Q(description__contains=query))
    return render(request,'search.html', {'query':query,'prod':prod})
