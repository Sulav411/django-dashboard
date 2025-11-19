from django.shortcuts import render,redirect
from product.models import Product
from django.contrib.auth.decorators import login_required
from .models import Cart
from django.urls import reverse
from django.contrib import messages

# Create your views here.

def homepage(request):
    products = Product.objects.all().order_by("created_at")[:8]
    return render(request,"userpage/userpage.html",{
        'products': products
    })

def all_products(request):
    products=Product.objects.all()
    return render(request,"userpage/all_products.html",{
        "products":products
    })

def product_details(request,product_id):
    products = Product.objects.get(id = product_id)
    return render(request,"userpage/product_detail.html",{
        'product':products
    })

#add to cart
@login_required
def add_to_cart(request,product_id):
    user = request.user
    product = Product.objects.get(id=product_id)
    cart_item = Cart.objects.filter(user=user,product=product)
    if cart_item.exists():
        messages.add_message(request,messages.ERROR,'Your product is already registered!')
        return redirect(reverse('product_details',args= [product.id]))
    else:
        Cart.objects.create(
            product=product,
            user=user
        )
    messages.add_message(request,messages.SUCCESS,'your product is not registered!')
    return redirect('all_cart_items')

@login_required

def show_cart_items(request):
    user = request.user
    cart =  Cart.objects.filter(user=user)
    return render(request,"userpage/cart_items.html",{
        "cart": cart
    })

def delete_cart_product(request,cart_id):
    cart_item = Cart.objects.get(id=cart_id)
    cart_item.delete()
    messages.add_message(request,messages.SUCCESS,'product has been deleted successfully!')
    return redirect('all-cart-items')
