from .models import Wishlist

def wishlist_count(request):
    if request.user.is_authenticated:
        wishlist_items = Wishlist.objects.filter(user=request.user)
        return {
            'wishlist_count': wishlist_items.count(),
            'wishlist_items': wishlist_items
        }
    return {
        'wishlist_count': 0,
        'wishlist_items': []
    }
