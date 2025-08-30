from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from django.db.models import Q


def home1(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    context = {
        'categories': categories,
        'products': products,
    }
    return render(request, 'products/home1.html', context)

def home(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    context = {
        'categories': categories,
        'products': products,
    }
    return render(request, 'products/home.html', context)


def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_detail.html', {'product': product})


# ✅ Categories list
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'products/category_list.html', {'categories': categories})

def product_search(request):
    query = request.GET.get('q', '')
    categories = Category.objects.all()  # for navbar dropdown
    
    if query:
        results = Product.objects.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query) | 
            Q(category__name__icontains=query)
        )
    else:
        results = Product.objects.none()
    
    return render(request, 'products/product_search.html', {
        'query': query,
        'results': results,
        'categories': categories,
    })

# ✅ Products inside a category (by ID instead of slug)
def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()  # For dropdown
    return render(request, 'products/category_products.html', {
        'category': category,
        'products': products,
        'categories': categories,
        'current_category': category,
    })
