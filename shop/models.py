from django.db import models
from accounts.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='分类名称')
    description = models.TextField(blank=True, verbose_name='分类描述')
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name='分类图片')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        db_table = 'category'
        verbose_name = '商品分类'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class Flower(models.Model):
    name = models.CharField(max_length=200, verbose_name='商品名称')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='所属分类')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='价格')
    stock = models.IntegerField(default=0, verbose_name='库存')
    description = models.TextField(verbose_name='商品描述')
    image = models.ImageField(upload_to='flowers/', blank=True, null=True, verbose_name='商品图片')
    is_featured = models.BooleanField(default=False, verbose_name='是否推荐')
    sales = models.IntegerField(default=0, verbose_name='销量')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'flower'
        verbose_name = '鲜花商品'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    flower = models.ForeignKey(Flower, on_delete=models.CASCADE, verbose_name='商品')
    quantity = models.IntegerField(default=1, verbose_name='数量')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='添加时间')

    class Meta:
        db_table = 'cart'
        verbose_name = '购物车'
        verbose_name_plural = verbose_name
        unique_together = ['user', 'flower']

    def __str__(self):
        return f'{self.user.username} - {self.flower.name}'

    def subtotal(self):
        return self.flower.price * self.quantity


class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', '待处理'),
        ('confirmed', '已确认'),
        ('shipped', '已发货'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    )

    ORDER_TYPE_CHOICES = (
        ('normal', '普通订单'),
        ('reservation', '预订订单'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    order_no = models.CharField(max_length=50, unique=True, verbose_name='订单号')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='总金额')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='订单状态')
    order_type = models.CharField(max_length=20, choices=ORDER_TYPE_CHOICES, default='normal', verbose_name='订单类型')
    receiver_name = models.CharField(max_length=100, verbose_name='收货人姓名')
    receiver_phone = models.CharField(max_length=20, verbose_name='收货人电话')
    receiver_address = models.TextField(verbose_name='收货地址')
    reservation_date = models.DateField(null=True, blank=True, verbose_name='预订日期')
    remark = models.TextField(blank=True, verbose_name='备注')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        db_table = 'order'
        verbose_name = '订单'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.order_no


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='订单')
    flower = models.ForeignKey(Flower, on_delete=models.CASCADE, verbose_name='商品')
    quantity = models.IntegerField(verbose_name='数量')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='单价')

    class Meta:
        db_table = 'order_item'
        verbose_name = '订单明细'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.order.order_no} - {self.flower.name}'

    def subtotal(self):
        return self.price * self.quantity


class Review(models.Model):
    RATING_CHOICES = (
        (1, '1星'),
        (2, '2星'),
        (3, '3星'),
        (4, '4星'),
        (5, '5星'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='用户')
    flower = models.ForeignKey(Flower, on_delete=models.CASCADE, related_name='reviews', verbose_name='商品')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='订单')
    rating = models.IntegerField(choices=RATING_CHOICES, verbose_name='评分')
    content = models.TextField(verbose_name='评价内容')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='评价时间')

    class Meta:
        db_table = 'review'
        verbose_name = '商品评价'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.user.username} - {self.flower.name}'
