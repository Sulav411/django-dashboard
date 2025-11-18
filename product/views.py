from django.shortcuts import render,redirect
from .models import Product,Category
from .forms import ProductForm
from .forms import CategoryForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from accounts.auth import admin_only

# Create your views here.


# def index(request):

#     products= Product.objects.all()

#     return render(request,"product/index.html",{
#         'products':products
#     })
@login_required
@admin_only
def product(request):
    products=Product.objects.all()
    return render(request,"product/product.html",{
        "products":products
    })

@login_required
@admin_only
def dashboard(request):
    return render(request,"dashboard/dashboard.html")

@login_required
@admin_only
def delete_product(request,product_id):
    product= Product.objects.get(id=product_id)
    product.delete()
    messages.add_message(request,messages.SUCCESS,' Product has been deleted successfully!')
    return redirect('all-products')

@login_required
@admin_only
def update_product(request,product_id):
   product = Product.objects.get(id=product_id)

   if request.method == "POST":
       form = ProductForm(request.POST, request.FILES, instance=product)
       if form.is_valid():
           form.save()
           messages.add_message(request,messages.SUCCESS,' Your product has been edited successfulyy!')
           return redirect('all-products')
       else:
           return  render(request,"product/update_product.html",{
       "form":ProductForm(instance=product)})
           

   return  render(request,"product/update_product.html",{
       "form":ProductForm(instance=product)
   })

@login_required
@admin_only
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.add_message(request,messages.SUCCESS,' Succesfully Registered')
            return redirect('all-products')
        else:
             return  render(request,"product/add_products.html",{
       "form":form})
        
    return render(request,"product/add_products.html",{
            'form': ProductForm()
     })




@login_required
@admin_only
def category(request):
    category=Category.objects.all()
    return render(request,"product/categories.html",{
        "category":category
    })

@login_required
@admin_only
def delete_category(request,category_id):
    category= Category.objects.get(id=category_id)
    category.delete()
    messages.add_message(request,messages.SUCCESS,'Category has been deleted successfully!')
    return redirect('category')

@login_required
@admin_only
def add_categories(request):
    if request.method == "POST":
        form = CategoryForm(request.POST,request.FILES)
        if form.is_valid(): 
            form.save()
            messages.add_message(request,messages.SUCCESS,'Category has been updated!')
            return redirect('category')
        else:
            return render(request,"product/add_categories.html",{
                'form': form
            })
        
    return render(request,"product/add_categories.html",{
        'form': CategoryForm()
    })

@admin_only
@login_required
def update_categories(request,category_id):
   category= Category.objects.get(id=category_id)

   if request.method == "POST":
       form = CategoryForm(request.POST, request.FILES, instance=category)
       if form.is_valid():
           form.save()
           messages.add_message(request,messages.SUCCESS,'Category has been updated!')
           return redirect('category')
       else:
           return  render(request,"product/update_categories.html",{
       "form":CategoryForm(instance=category)})
           

   return  render(request,"product/update_categories.html",{
       "form":CategoryForm(instance=category)
   })