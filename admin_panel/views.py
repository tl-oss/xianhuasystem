from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from shop.models import Category, Flower, Order, OrderItem, Review
from accounts.models import User
from django import forms


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class FlowerForm(forms.ModelForm):
    class Meta:
        model = Flower
        fields = ['name', 'category', 'price', 'stock', 'description', 'image', 'is_featured']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if field.__class__.__name__ != 'CheckboxInput':
                field.widget.attrs['class'] = 'form-control'


def is_admin(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(is_admin)
def dashboard(request):
    total_orders = Order.objects.count()
    total_sales = Order.objects.filter(status='completed').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    total_users = User.objects.count()
    total_flowers = Flower.objects.count()

    today = timezone.now().date()
    orders_today = Order.objects.filter(created_at__date=today).count()
    sales_today = Order.objects.filter(created_at__date=today, status='completed').aggregate(Sum('total_amount'))['total_amount__sum'] or 0

    last_7_days = today - timedelta(days=7)
    orders_last_7 = Order.objects.filter(created_at__date__gte=last_7_days).count()
    sales_last_7 = Order.objects.filter(created_at__date__gte=last_7_days, status='completed').aggregate(Sum('total_amount'))['total_amount__sum'] or 0

    recent_orders = Order.objects.all().order_by('-created_at')[:10]

    top_flowers = Flower.objects.annotate(
        total_sold=Sum('orderitem__quantity')
    ).order_by('-total_sold')[:5]

    category_sales = Category.objects.annotate(
        sales_count=Count('flower__orderitem')
    ).order_by('-sales_count')

    return render(request, 'admin_panel/dashboard.html', {
        'total_orders': total_orders,
        'total_sales': total_sales,
        'total_users': total_users,
        'total_flowers': total_flowers,
        'orders_today': orders_today,
        'sales_today': sales_today,
        'orders_last_7': orders_last_7,
        'sales_last_7': sales_last_7,
        'recent_orders': recent_orders,
        'top_flowers': top_flowers,
        'category_sales': category_sales,
    })


@user_passes_test(is_admin)
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'admin_panel/category_list.html', {'categories': categories})


@user_passes_test(is_admin)
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_panel:category_list')
    else:
        form = CategoryForm()
    return render(request, 'admin_panel/category_form.html', {'form': form, 'title': '添加分类'})


@user_passes_test(is_admin)
def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            form.save()
            return redirect('admin_panel:category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'admin_panel/category_form.html', {'form': form, 'title': '编辑分类'})


@user_passes_test(is_admin)
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('admin_panel:category_list')


@user_passes_test(is_admin)
def flower_list(request):
    flowers = Flower.objects.all()
    return render(request, 'admin_panel/flower_list.html', {'flowers': flowers})


@user_passes_test(is_admin)
def flower_create(request):
    if request.method == 'POST':
        form = FlowerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_panel:flower_list')
    else:
        form = FlowerForm()
    return render(request, 'admin_panel/flower_form.html', {'form': form, 'title': '添加商品'})


@user_passes_test(is_admin)
def flower_edit(request, pk):
    flower = get_object_or_404(Flower, pk=pk)
    if request.method == 'POST':
        form = FlowerForm(request.POST, request.FILES, instance=flower)
        if form.is_valid():
            form.save()
            return redirect('admin_panel:flower_list')
    else:
        form = FlowerForm(instance=flower)
    return render(request, 'admin_panel/flower_form.html', {'form': form, 'title': '编辑商品'})


@user_passes_test(is_admin)
def flower_delete(request, pk):
    flower = get_object_or_404(Flower, pk=pk)
    flower.delete()
    return redirect('admin_panel:flower_list')


@user_passes_test(is_admin)
def order_list(request):
    status = request.GET.get('status')
    orders = Order.objects.all()
    if status:
        orders = orders.filter(status=status)
    return render(request, 'admin_panel/order_list.html', {'orders': orders})


@user_passes_test(is_admin)
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'admin_panel/order_detail.html', {'order': order})


@user_passes_test(is_admin)
def order_update_status(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        status = request.POST.get('status')
        order.status = status
        order.save()
    return redirect('admin_panel:order_detail', pk=pk)


@user_passes_test(is_admin)
def user_list(request):
    users = User.objects.all()
    return render(request, 'admin_panel/user_list.html', {'users': users})


@user_passes_test(is_admin)
def review_list(request):
    reviews = Review.objects.all().order_by('-created_at')
    return render(request, 'admin_panel/review_list.html', {'reviews': reviews})
