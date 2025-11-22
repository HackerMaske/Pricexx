from django.shortcuts import render, get_object_or_404
from .models import Product, PriceEntry, Store

def home(request):
    q = request.GET.get('q','').strip()
    if q:
        products = Product.objects.filter(name__icontains=q)
    else:
        products = Product.objects.all()
    return render(request,'products/home.html',{'products':products, 'q':q})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    prices = product.prices.select_related('store').order_by('price')
    return render(request,'products/detail.html',{'product':product,'prices':prices})
