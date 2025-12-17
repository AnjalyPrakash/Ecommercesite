from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from .models import Cart, Item
from storeapp.models import Product, SizeVarient

@login_required
def add_to_cart(request, product_id):

    if request.method != "POST":
        return redirect('cart_page')

    product = get_object_or_404(Product, id=product_id)

    size = request.POST.get('size')
    colour = request.POST.get('colour')
    quantity = int(request.POST.get('quantity', 1))

    # safety check
    if not size or not colour:
        return redirect(product.get_url())

    variant = get_object_or_404(
        SizeVarient,
        product=product,
        sizes=size,
        colour=colour
    )

    # 🔴 STOCK CHECK
    if variant.stock < quantity:
        return redirect(product.get_url())  # or show message "Out of stock"

    cart, _ = Cart.objects.get_or_create(user=request.user)

    item, created = Item.objects.get_or_create(
        cart=cart,
        product=product,
        variant=variant,
        defaults={'quantity': quantity}
    )

    if not created:
        # 🔴 check stock again for existing item
        if variant.stock < item.quantity + quantity:
            return redirect(product.get_url())
        item.quantity += quantity
        item.save()

    return redirect('cart_page')




@login_required
def cart_page(request):
    cart = get_object_or_404(Cart, user=request.user)
    items = Item.objects.filter(cart=cart, active=True)

    total = sum(item.product.price * item.quantity for item in items)

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })

@login_required
def increase_quantity(request, item_id):
    item = get_object_or_404(Item, id=item_id, cart__user=request.user)
    variant = item.variant

    # 🔴 STOCK CHECK
    if item.quantity < variant.stock:
        item.quantity += 1
        item.save()

    return redirect('cart_page')


@login_required
def decrease_quantity(request, item_id):
    item = get_object_or_404(Item, id=item_id, cart__user=request.user)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart_page')




@login_required
def remove_item(request, item_id):
    item = get_object_or_404(
        Item,
        id=item_id,
        cart__user=request.user
    )
    item.delete()
    return redirect('cart_page')
