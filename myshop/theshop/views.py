from django.shortcuts import render, get_object_or_404
from .models import Category, Product

# Create your views here.
from django.http import HttpResponse
from django.views import View


class HiView(View):
    def get(self, request):
        context = {"message": "Hi there! What is your name?"}
        return render(request, "theshop/hi.html", context)

    def post(self, request):
        name = request.POST.get("name", "stranger")
        message = f"Hi, {name}!"
        context = {"message": message}
        return render(request, "theshop/hi.html", context)


def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    return render(request,
                  'theshop/product/list.html',
                  {'category': category,
                   'categories': categories,
                   'products': products})

from cart.forms import CartAddProductForm

def product_detail(request, id, slug):
    product = get_object_or_404(Product,
                                id=id,
                                slug=slug,
                                available=True)
    cart_product_form = CartAddProductForm()
    return render(request,
                  'theshop/product/detail.html',
                  {'product': product,
                   'cart_product_form': cart_product_form})
