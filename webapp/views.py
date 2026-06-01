from django.shortcuts import render, get_object_or_404, redirect
from webapp.models import Category, Product
from decimal import Decimal

def products_view(request):
    products = Product.objects.all()
    return render(request, 'products/index.html', {'products': products})

def product_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/view.html', {'product': product})

def product_add_view(request):
    if request.method == 'GET':
        categories = Category.objects.all()
        return render(request, 'products/add.html', {'categories': categories})
    elif request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
        price = request.POST.get('price')
        image = request.POST.get('image')

        category = get_object_or_404(Category, pk=category_id)
        product = Product.objects.create(
            name=name, description=description, category=category,
            price=Decimal(price), image=image
        )
        return redirect('product_view', pk=product.pk)


def product_edit_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'GET':
        categories = Category.objects.all()
        return render(request, 'products/edit.html', {'product': product, 'categories': categories})
    elif request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        category_id = request.POST.get('category')
        product.category = get_object_or_404(Category, pk=category_id)
        product.price = Decimal(request.POST.get('price'))
        product.image = request.POST.get('image')
        product.save()
        return redirect('product_view', pk=product.pk)

def product_delete_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect('products_view')

def categories_view(request):
    categories = Category.objects.all()
    return render(request, 'categories/index.html', {'categories': categories})

def category_add_view(request):
    if request.method == 'GET':
        return render(request, 'categories/add.html')
    elif request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        Category.objects.create(name=name, description=description)
        return redirect('categories_view')

def category_edit_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'GET':
        return render(request, 'categories/edit.html', {'category': category})
    elif request.method == 'POST':
        category.name = request.POST.get('name')
        category.description = request.POST.get('description')
        category.save()
        return redirect('categories_view')

def category_delete_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('categories_view')