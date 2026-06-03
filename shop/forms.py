from django import forms
from .models import Order, Review


class OrderForm(forms.ModelForm):
    order_type = forms.ChoiceField(
        choices=Order.ORDER_TYPE_CHOICES,
        widget=forms.RadioSelect,
        initial='normal',
        label='订单类型'
    )
    reservation_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'}),
        label='预订日期'
    )

    class Meta:
        model = Order
        fields = ['order_type', 'receiver_name', 'receiver_phone', 'receiver_address', 'reservation_date', 'remark']
        labels = {
            'receiver_name': '收货人姓名',
            'receiver_phone': '收货人电话',
            'receiver_address': '收货地址',
            'remark': '备注',
        }
        widgets = {
            'remark': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field_name != 'order_type':
                field.widget.attrs['class'] = 'form-control'


class ReviewForm(forms.ModelForm):
    rating = forms.ChoiceField(
        choices=Review.RATING_CHOICES,
        widget=forms.RadioSelect,
        initial=5,
        label='评分'
    )

    class Meta:
        model = Review
        fields = ['rating', 'content']
        labels = {
            'content': '评价内容',
        }
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
        }
