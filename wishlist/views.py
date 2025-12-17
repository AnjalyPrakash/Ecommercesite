from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from storeapp.models import Product
from wishlist.models import Wishlist


# Create your views here.
@login_required
def add_to_wishlist(request, product_id):
    if request.method != 'POST':
        return redirect('wishlist_page')

    product = get_object_or_404(Product, id=product_id)

    # Create a wishlist entry if it doesn't exist
    Wishlist.objects.get_or_create(user=request.user, product=product)

    return redirect('wishlist_page')

@login_required
def wishlist(request):
    wishlist_items = Wishlist.objects.filter(user=request.user)
    return render(request,'wishlist.html',{'prod': wishlist_items})

@login_required
def remove_wishlist(request,prod_id):
    prod=get_object_or_404( Wishlist,
        id=prod_id,
        user=request.user)
    prod.delete()
    return redirect('wishlist_page')