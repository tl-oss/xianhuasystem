from .models import Cart, Category


def cart_counter(request):
    cart_count = 0
    if request.user.is_authenticated:
        cart_count = Cart.objects.filter(user=request.user).count()
    return {'cart_count': cart_count}


def categories(request):
    return {'categories': Category.objects.all()}
