from django.urls import path
from . import views

urlpatterns = [
    path('',views.homepage,name='homepage'),
    path('products/',views.all_products,name='products'),
    path('product_details/<int:product_id>/',views.product_details,name='product_details'),
    path('add-to-cart/<int:product_id>/',views.add_to_cart,name='add-to-cart'),
    path('all_cart_items',views.show_cart_items,name='all-cart-items'),
    path('delete_cart_product/<int:cart_id>/',views.delete_cart_product,name='delete-cart-product')
]

