from django.shortcuts import render, get_object_or_404, redirect
from .models import Category, Product, Order, OrderItem, Customer
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ro‘yxatdan muvaffaqiyatli o‘tdingiz!')
            return redirect('login')  # login url nomi
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

def product_list(request):
    products = Product.objects.filter(is_available=True)
    categories = Category.objects.all()
    return render(request, 'shop/product_list.html', {'products': products, 'categories': categories})

def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, is_available=True)
    return render(request, 'shop/category_products.html', {'category': category, 'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'shop/product_detail.html', {'product': product})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    customer, created = Customer.objects.get_or_create(user=request.user)
    order, created = Order.objects.get_or_create(customer=customer, status='pending')

    order_item, created = OrderItem.objects.get_or_create(
        order=order,
        product=product,
        defaults={'quantity': 1, 'price': product.price}
    )

    if not created:
        order_item.quantity += 1
        order_item.save()

  
    order.total_price = sum(item.price * item.quantity for item in order.orderitem_set.all())
    order.save()

    messages.success(request, f"{product.name} savatga qo‘shildi!")
    return redirect('shop:product_list')

@login_required
def cart_view(request):
    customer, created = Customer.objects.get_or_create(user=request.user)
    order = Order.objects.filter(customer=customer, status='pending').first()
    items = order.orderitem_set.all() if order else []

    return render(request, 'shop/cart.html', {'order': order, 'items': items})
