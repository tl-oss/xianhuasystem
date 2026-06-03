from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count, Avg
from django.utils import timezone
from datetime import datetime, timedelta
import uuid
from .models import Category, Flower, Cart, Order, OrderItem, Review
from .forms import OrderForm, ReviewForm


def home(request):
    featured_flowers = Flower.objects.filter(is_featured=True)[:8]
    latest_flowers = Flower.objects.all().order_by('-created_at')[:6]
    return render(request, 'shop/home.html', {
        'featured_flowers': featured_flowers,
        'latest_flowers': latest_flowers,
    })


def flower_list(request):
    category_id = request.GET.get('category')
    keyword = request.GET.get('keyword')

    flowers = Flower.objects.all()

    if category_id:
        flowers = flowers.filter(category_id=category_id)

    if keyword:
        flowers = flowers.filter(
            Q(name__icontains=keyword) |
            Q(description__icontains=keyword)
        )

    categories = Category.objects.all()
    return render(request, 'shop/flower_list.html', {
        'flowers': flowers,
        'categories': categories,
        'current_category': int(category_id) if category_id else None,
        'keyword': keyword,
    })


def flower_detail(request, flower_id):
    flower = get_object_or_404(Flower, id=flower_id)
    reviews = Review.objects.filter(flower=flower).order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    return render(request, 'shop/flower_detail.html', {
        'flower': flower,
        'reviews': reviews,
        'avg_rating': avg_rating,
    })


@login_required
def add_to_cart(request, flower_id):
    flower = get_object_or_404(Flower, id=flower_id)
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        flower=flower,
        defaults={'quantity': 1}
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, f'{flower.name} 已添加到购物车！')
    return redirect('shop:cart')


@login_required
def cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.subtotal() for item in cart_items)
    return render(request, 'shop/cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


@login_required
def update_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    quantity = int(request.POST.get('quantity', 1))
    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('shop:cart')


@login_required
def remove_from_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    cart_item.delete()
    return redirect('shop:cart')


@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)
    if not cart_items:
        messages.error(request, '购物车为空！')
        return redirect('shop:cart')

    total = sum(item.subtotal() for item in cart_items)

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.order_no = datetime.now().strftime('%Y%m%d%H%M%S') + str(uuid.uuid4().hex[:4]).upper()
            order.total_amount = total
            order.save()

            for cart_item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    flower=cart_item.flower,
                    quantity=cart_item.quantity,
                    price=cart_item.flower.price
                )
                cart_item.flower.sales += cart_item.quantity
                cart_item.flower.stock -= cart_item.quantity
                cart_item.flower.save()

            cart_items.delete()
            messages.success(request, '订单提交成功！')
            return redirect('shop:order_detail', order_id=order.id)
    else:
        initial_data = {
            'receiver_name': request.user.username,
            'receiver_phone': request.user.phone,
            'receiver_address': request.user.address,
        }
        form = OrderForm(initial=initial_data)

    return render(request, 'shop/checkout.html', {
        'form': form,
        'cart_items': cart_items,
        'total': total,
    })


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    reviewed_items = set()
    reviews = Review.objects.filter(order=order, user=request.user)
    for review in reviews:
        reviewed_items.add(review.flower.id)
    return render(request, 'shop/order_detail.html', {
        'order': order,
        'reviewed_items': reviewed_items,
    })


@login_required
def order_cancel(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if order.status == 'pending':
        order.status = 'cancelled'
        order.save()
        for item in order.items.all():
            item.flower.stock += item.quantity
            item.flower.sales -= item.quantity
            item.flower.save()
        messages.success(request, '订单已取消！')
    return redirect('accounts:my_orders')


@login_required
def confirm_receipt(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if order.status in ('pending', 'confirmed', 'shipped'):
        order.status = 'completed'
        order.save()
        messages.success(request, '已确认收货！现在可以对商品进行评价了')
    return redirect('shop:order_detail', order_id=order.id)


@login_required
def add_review(request, order_id, flower_id):
    order = get_object_or_404(Order, id=order_id, user=request.user, status='completed')
    flower = get_object_or_404(Flower, id=flower_id)

    existing_review = Review.objects.filter(user=request.user, flower=flower, order=order).first()
    if existing_review:
        messages.error(request, '您已经评价过该商品！')
        return redirect('shop:order_detail', order_id=order_id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.flower = flower
            review.order = order
            review.save()
            messages.success(request, '评价成功！')
            return redirect('shop:order_detail', order_id=order_id)
    else:
        form = ReviewForm()

    return render(request, 'shop/add_review.html', {
        'form': form,
        'order': order,
        'flower': flower,
    })
