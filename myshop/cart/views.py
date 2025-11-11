from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from theshop.models import Product
from .cart import Cart
from .forms import CartAddProductForm

from django.http import JsonResponse

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(product=product,
                 quantity=cd['quantity'],
                 override_quantity=cd['override'])
        return JsonResponse({'status': 'ok',
                             'total_items': len(cart),
                             'total_price': cart.get_total_price()})
    return JsonResponse({'status': 'error', 'errors': form.errors})

@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart:cart_detail')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'cart/detail.html', {'cart': cart})
