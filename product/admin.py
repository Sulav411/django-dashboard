from django.contrib import admin
from .models import Category,Product

# Register your models here.
# admin.site.register(Category)

@admin.register(Category)

class Categoryadmin(admin.ModelAdmin):
    list_display= ('category_name','created_at','updated_at')
    list_filter= ('created_at','updated_at','category_name')

@admin.register(Product)

class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name','price','in_stock','description','category','created_at','updated_at')
    list_filter = ('created_at','category','in_stock')
    list_editable = ('in_stock','price')