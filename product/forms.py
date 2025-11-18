from django import forms
from .models import Product
from .models import Category

class ProductForm(forms.ModelForm):

    class Meta:
        model= Product
        fields= ['product_name','price','description','in_stock','image','category']

class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = ['category_name']