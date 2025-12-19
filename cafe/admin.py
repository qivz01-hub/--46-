# cafe/admin.py
from django.contrib import admin
from .models import Category, Product, Promotion

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'id']
    list_editable = ['order']
    search_fields = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'is_active', 'order']
    list_filter = ['category', 'is_active']
    list_editable = ['price', 'is_active', 'order']
    search_fields = ['name']
    list_per_page = 20

@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'is_active']
    list_editable = ['is_active']