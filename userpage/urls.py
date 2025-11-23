from django.urls import path
from . import views

urlpatterns = [
    path('',views.homepage,name='homepage'),
    path('products/',views.all_products,name='products'),
    path('product_details/<int:product_id>/',views.product_details,name='product_details'),
    path('add-to-cart/<int:product_id>/',views.add_to_cart,name='add-to-cart'),
    path('all_cart_items',views.show_cart_items,name='all-cart-items'),
    path('delete_cart_product/<int:cart_id>/',views.delete_cart_product,name='delete-cart-product'),
    path('order_now/<int:item_id>/<int:product_id>',views.order_now,name="order-now"),
    path('order-history/',views.order_history,name='order-history'),
    path('esewa_form/',views.EsewaView.as_view(),name='esewa_form'),
    path('esewa_verify/<int:order_id>/<int:cart_id>/',views.esewa_verify,name='esewa-verify')
]
