from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings

from .models import Product
from .forms import ProductForm, RegisterForm


# REGISTER
def register(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # SEND WELCOME EMAIL
            send_mail(
                'Welcome to Inventory Project',
                f'Hello {user.username}, Welcome to our website.',
                settings.EMAIL_HOST_USER,
                [user.email],
                fail_silently=False,
            )

            login(request, user)

            return redirect('/')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


# PRODUCT LIST (PUBLIC)
def product_list(request):

    products = Product.objects.all()

    return render(request, 'product_list.html', {
        'products': products
    })


# CREATE PRODUCT
@login_required
def create_product(request):

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = ProductForm()

    return render(request, 'product_form.html', {
        'form': form
    })


# UPDATE PRODUCT
@login_required
def update_product(request, pk):

    product = get_object_or_404(Product, id=pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = ProductForm(instance=product)

    return render(request, 'product_form.html', {
        'form': form
    })


# DELETE PRODUCT
@login_required
def delete_product(request, pk):

    product = get_object_or_404(Product, id=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('/')

    return render(request, 'delete.html', {
        'product': product
    })