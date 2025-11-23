from django.urls import path
from . import views


urlpatterns = [
    path('all-products/', views.product,name='all-products'),
    path('delete-product/<int:product_id>/',views.delete_product,name='delete-product'),
    path('update-product/<int:product_id>/',views.update_product,name='update-product'),
    path('add-product/',views.add_product,name='add-product'),
    path('add-categories/',views.add_categories,name='add-categories',),
    path('update-categories/<int:category_id>/',views.update_categories,name='update-categories'),
    path('all-categories/', views.category, name='category'),
    path('delete-category/<int:category_id>/',views.delete_category, name='delete-category',),
    # path('show-all-orders',views.show_all_orders,name='show-all-orders'),
    path('product/order_status/<int:order_id>/<str:action>/',views.order_status,name='order_status'),
    path('customer_list/',views.customer_list,name='customer-list'),
    path('order-status/',views.order_status,name='order-status'),
    path('update_order_status/<int:order_id>/<str:action>/',views.update_order_status,name='update_order_status')
]