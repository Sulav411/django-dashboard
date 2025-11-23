from django.shortcuts import render,redirect,reverse
from product.models import Product
from django.contrib.auth.decorators import login_required
from .models import Cart,Order
from django.urls import reverse
from django.contrib import messages
from .forms import OrderForm
from django.views import View
import uuid
from .esewa_signature import gensha256
import json
import base64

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
    return redirect('all-cart-items')

@login_required

def show_cart_items(request):
    user = request.user
    cart =  Cart.objects.filter(user=user)
    return render(request,"userpage/cart_items.html",{
        "cart": cart
    })

def delete_cart_product(request,item_id):
    cart_item = Cart.objects.get(id=item_id)
    cart_item.delete()
    messages.add_message(request,messages.SUCCESS,'product has been deleted successfully!')
    return redirect('all-cart-items')


def order_now(request,item_id,product_id):
    user = request.user
    product = Product.objects.get(id=product_id)
    cart = Cart.objects.get(id=item_id)

    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            quantity = data['quantity']
            address = data['address']
            phone = data['phone']
            payment_method = data['payment_method']
            total_price = product.price * quantity
            print(data)

            order = Order.objects.create(
                product = product,
                user = user,
                quantity = quantity,
                address = address,
                phone = phone,
                payment_method = payment_method,
                total_price =total_price
            ) 

            if order.payment_method == "cash":
                cart.delete()
                return redirect('order-history')
            
            elif order.payment_method == 'esewa':
                return redirect(reverse("esewa_form")+"?o_id="+str(order.id)+"&c_id="+str(cart.id))
            
            

    return render(request,"userpage/order_form.html",{
        'form': OrderForm,
        'product_name':product.product_name,
        'price':product.price,
        'product_image':product.image
    })

    
@login_required
def order_history(request):
    user = request.user
    orders = Order.objects.filter(user = user)
    return render(request,"userpage/order_history.html",{
        'orders': orders
    })

class EsewaView(View):
    def get(self,request,*args,**kwargs):
        o_id = request.GET.get('o_id')
        c_id = request.GET.get('c_id')
        cart = Cart.objects.get(id= int(c_id))
        order = Order.objects.get(id=int(o_id))

        uuid_val = uuid.uuid4()

        secret_key = '8gBm/:&EnhH.1/q';
        data_to_sign = f"total_amount={order.total_price},transaction_uuid={uuid_val},product_code=EPAYTEST"
        result = gensha256(secret_key,data_to_sign)

        data = {
            'amount': order.product.price,
            'total_amount': order.total_price,
            'transaction_uuid': uuid_val,
            'product_code': 'EPAYTEST',
            'signature': result
        }

        return render(request,"userpage/esewaform.html",{
            'order':order,
            'cart' :cart,
            'data':data
        })
        

@login_required
def esewa_verify(request,order_id,cart_id):
    data = request.GET.get('data')
    decoded_data = base64.b64decode(data).decode('utf-8')
    map_data = json.loads(decoded_data)
    order = Order.objects.get(id= order_id)
    cart = Cart.objects.get(id= cart_id)

    if map_data.get('status') == 'COMPLETE':
        order.payment_status = 'paid'
        order.order_status = 'delivered'
        order.save()
        cart.delete()

    return redirect('order-history') 