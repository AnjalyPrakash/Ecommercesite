from django.urls import path
from .import views

urlpatterns=[
    path('',views.home,name='home'),
    path('shop/',views.shop,name='shop'),
    path('search/',views.searching,name='search'),
    path('<slug:c_slug>/', views.product, name='ct_prod'),
    path('<slug:c_slug>/<slug:p_slug>', views.prod_detail, name='detail')
]
