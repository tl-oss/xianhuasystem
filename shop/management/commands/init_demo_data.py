from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from shop.models import Category, Flower, Order, OrderItem, Review
from decimal import Decimal
import random
from datetime import timedelta
from django.utils import timezone

User = get_user_model()


class Command(BaseCommand):
    help = '初始化演示数据'

    def handle(self, *args, **options):
        self.stdout.write('开始初始化演示数据...')

        categories_data = [
            {'name': '玫瑰花', 'description': '象征爱情的经典鲜花，多种颜色可选'},
            {'name': '百合花', 'description': '纯洁高雅，寓意百年好合'},
            {'name': '康乃馨', 'description': '母亲节首选，温馨感恩之花'},
            {'name': '向日葵', 'description': '阳光明媚，积极向上的象征'},
            {'name': '混搭花束', 'description': '多种鲜花搭配，精美设计'},
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            categories.append(category)
            if created:
                self.stdout.write(f'创建分类: {category.name}')
            else:
                self.stdout.write(f'分类已存在: {category.name}')

        flowers_data = [
            {'name': '红玫瑰11枝', 'category': 0, 'price': 128.00, 'stock': 50,
             'description': '精选优质红玫瑰11枝，搭配满天星、黄莺，精美包装。花语：一心一意的爱。', 'is_featured': True},
            {'name': '粉玫瑰19枝', 'category': 0, 'price': 188.00, 'stock': 30,
             'description': '粉色玫瑰19枝，浪漫粉色，送给最爱的她。花语：爱的最高点。', 'is_featured': True},
            {'name': '白玫瑰33枝', 'category': 0, 'price': 298.00, 'stock': 20,
             'description': '33枝白玫瑰，象征纯洁的爱情，三生三世的约定。', 'is_featured': False},
            {'name': '蓝色妖姬', 'category': 0, 'price': 388.00, 'stock': 15,
             'description': '精选蓝色妖姬，神秘高贵，独特的蓝色魅力。', 'is_featured': True},
            {'name': '香水百合', 'category': 1, 'price': 158.00, 'stock': 40,
             'description': '白色香水百合6枝，清香四溢，纯洁高雅。', 'is_featured': True},
            {'name': '粉百合', 'category': 1, 'price': 138.00, 'stock': 35,
             'description': '粉色百合8枝，温馨浪漫，适合各种场合。', 'is_featured': False},
            {'name': '多头百合', 'category': 1, 'price': 198.00, 'stock': 25,
             'description': '精选多头百合，花团锦簇，富贵吉祥。', 'is_featured': False},
            {'name': '粉色康乃馨', 'category': 2, 'price': 118.00, 'stock': 60,
             'description': '粉色康乃馨20枝，母亲节、教师节首选。', 'is_featured': True},
            {'name': '红色康乃馨', 'category': 2, 'price': 128.00, 'stock': 55,
             'description': '红色康乃馨19枝，祝母亲健康长寿。', 'is_featured': False},
            {'name': '康乃馨百合混搭', 'category': 2, 'price': 168.00, 'stock': 45,
             'description': '康乃馨与百合花束，温馨与纯洁的完美结合。', 'is_featured': False},
            {'name': '向日葵花束', 'category': 3, 'price': 138.00, 'stock': 40,
             'description': '向日葵6枝，阳光明媚，积极向上，送给朋友最佳选择。', 'is_featured': True},
            {'name': '向日葵玫瑰混搭', 'category': 3, 'price': 178.00, 'stock': 30,
             'description': '向日葵与玫瑰混搭，阳光与浪漫的完美结合。', 'is_featured': False},
            {'name': '生日蛋糕花束', 'category': 4, 'price': 258.00, 'stock': 25,
             'description': '创意蛋糕造型花束，玫瑰、康乃馨、百合多种鲜花搭配，生日惊喜首选。', 'is_featured': True},
            {'name': '韩式花束', 'category': 4, 'price': 228.00, 'stock': 20,
             'description': '韩式精美包装，玫瑰、洋桔梗、尤加利叶搭配，时尚浪漫。', 'is_featured': True},
            {'name': '开业花篮', 'category': 4, 'price': 388.00, 'stock': 15,
             'description': '高档开业花篮，百合、玫瑰、剑兰搭配，恭贺开业大吉。', 'is_featured': False},
        ]

        for flower_data in flowers_data:
            flower, created = Flower.objects.get_or_create(
                name=flower_data['name'],
                defaults={
                    'category': categories[flower_data['category']],
                    'price': Decimal(str(flower_data['price'])),
                    'stock': flower_data['stock'],
                    'description': flower_data['description'],
                    'is_featured': flower_data['is_featured'],
                    'sales': random.randint(0, 100),
                }
            )
            if created:
                self.stdout.write(f'创建商品: {flower.name}')
            else:
                self.stdout.write(f'商品已存在: {flower.name}')

        users_data = [
            {'username': 'testuser', 'email': 'test@example.com', 'password': 'test123456',
             'phone': '13800138000', 'is_staff': False},
            {'username': 'demo', 'email': 'demo@example.com', 'password': 'demo123456',
             'phone': '13900139000', 'is_staff': False},
        ]

        users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'phone': user_data['phone'],
                    'is_staff': user_data['is_staff'],
                }
            )
            if created:
                user.set_password(user_data['password'])
                user.save()
                self.stdout.write(f'创建用户: {user.username} (密码: {user_data["password"]})')
            else:
                self.stdout.write(f'用户已存在: {user.username}')
            users.append(user)

        all_flowers = list(Flower.objects.all())
        if users and all_flowers:
            self.stdout.write('创建演示订单...')

            for user in users[:1]:
                for i in range(3):
                    order = Order.objects.create(
                        user=user,
                        order_no=f'TEST{timezone.now().strftime("%Y%m%d%H%M%S")}{random.randint(1000, 9999)}',
                        total_amount=Decimal('0'),
                        status=random.choice(['pending', 'confirmed', 'shipped', 'completed', 'completed']),
                        order_type=random.choice(['normal', 'reservation']),
                        receiver_name=user.username,
                        receiver_phone=user.phone or '13800000000',
                        receiver_address='北京市朝阳区某某街道某某小区',
                        remark='测试订单备注',
                    )

                    selected_flowers = random.sample(all_flowers, min(random.randint(1, 3), len(all_flowers)))
                    total = Decimal('0')
                    for flower in selected_flowers:
                        quantity = random.randint(1, 2)
                        price = flower.price
                        OrderItem.objects.create(
                            order=order,
                            flower=flower,
                            quantity=quantity,
                            price=price,
                        )
                        total += price * quantity

                    order.total_amount = total
                    order.created_at = timezone.now() - timedelta(days=random.randint(1, 30))
                    order.save()
                    self.stdout.write(f'创建订单: {order.order_no} - ¥{total}')

                    if order.status == 'completed':
                        for flower in selected_flowers:
                            if random.choice([True, False]):
                                Review.objects.get_or_create(
                                    user=user,
                                    flower=flower,
                                    order=order,
                                    defaults={
                                        'rating': random.randint(4, 5),
                                        'content': random.choice([
                                            '鲜花很新鲜，包装精美，非常满意！',
                                            '配送很快，花束很漂亮，推荐购买！',
                                            '质量很好，下次还会再来。',
                                            '客服态度很好，花也很棒，好评！',
                                        ]),
                                    }
                                )
                                self.stdout.write(f'  创建评价: {flower.name}')

        self.stdout.write(self.style.SUCCESS('演示数据初始化完成！'))
        self.stdout.write('=' * 50)
        self.stdout.write('测试账号：')
        self.stdout.write('  普通用户: testuser / test123456')
        self.stdout.write('  普通用户: demo / demo123456')
        self.stdout.write('')
        self.stdout.write('请确保已创建超级管理员账号：')
        self.stdout.write('  python manage.py createsuperuser')
        self.stdout.write('=' * 50)
