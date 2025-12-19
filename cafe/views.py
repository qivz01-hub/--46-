from django.shortcuts import render
from .models import Product, Category, Promotion

def index(request):
    promotion = Promotion.objects.filter(is_active=True).first()
    return render(request, 'index.html', {
        'promotion': promotion,
        'page_title': 'Главная'
    })

def menu(request):
    categories = Category.objects.all()
    category_products = {}
    
    for category in categories:
        products = Product.objects.filter(category=category, is_active=True)
        if products.exists():
            category_products[category] = products
    
    return render(request, 'menu.html', {
        'category_products': category_products,
        'page_title': 'Меню'
    })

def preorder(request):
    products = Product.objects.filter(is_active=True)
    return render(request, 'preorder.html', {
        'products': products,
        'page_title': 'Предзаказ'
    })

def contacts(request):
    return render(request, 'contacts.html', {
        'page_title': 'Контакты'
    })