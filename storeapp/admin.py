from django.contrib import admin
from .models import *

# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug':('name',)}
    list_display = ['name', 'description']
    list_editable = ['description']
admin.site.register(Category,CategoryAdmin)

class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug':('name',)}
    list_display = ['name','description','cat','price']
    list_editable = ['description','cat','price']
admin.site.register(Product,ProductAdmin)


class SizeVarientAdmin(admin.ModelAdmin):
    list_display = ['product', 'stock','colour','sizes']
    list_editable = [ 'stock','colour','sizes']
admin.site.register(SizeVarient,SizeVarientAdmin)



