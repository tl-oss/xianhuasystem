from django.contrib import admin
from .models import Category, Flower, Cart, Order, OrderItem, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(Flower)
class FlowerAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'sales', 'is_featured', 'created_at']
    list_filter = ['category', 'is_featured']
    search_fields = ['name', 'description']
    list_editable = ['is_featured', 'stock']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'flower', 'quantity', 'created_at']
    list_filter = ['user']
    search_fields = ['user__username', 'flower__name']


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['flower', 'quantity', 'price', 'subtotal']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_no', 'user', 'total_amount', 'status', 'order_type', 'created_at']
    list_filter = ['status', 'order_type', 'created_at']
    search_fields = ['order_no', 'user__username', 'receiver_name', 'receiver_phone']
    inlines = [OrderItemInline]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'flower', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['user__username', 'flower__name', 'content']
