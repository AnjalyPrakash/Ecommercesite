from .models import Cart


def count(request):
    item_count = 0


    if request.path.startswith('/admin'):
        return {}

    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            items = cart.items.filter(active=True)

            for item in items:
                item_count += item.quantity

        except Cart.DoesNotExist:
            item_count = 0

    return {'itc': item_count}
