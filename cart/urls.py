from django.urls import path
from . import views

urlpatterns = [
    path('cart-page/', views.cart_page, name='cart_page'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('increase/<int:item_id>/', views.increase_quantity, name='increase_qty'),
    path('decrease/<int:item_id>/', views.decrease_quantity, name='decrease_qty'),
    path('remove/<int:item_id>/', views.remove_item, name='remove_item'),
]
