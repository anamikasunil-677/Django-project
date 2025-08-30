from django.contrib import admin
from .models import Product,Category

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
  list_display = ('name', 'price', 'stock', 'category', 'image')  

admin.site.register(Category)