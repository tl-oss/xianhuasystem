from django.urls import path
from . import views

app_name = 'admin_panel'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.category_create, name='category_create'),
    path('categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    path('flowers/', views.flower_list, name='flower_list'),
    path('flowers/create/', views.flower_create, name='flower_create'),
    path('flowers/<int:pk>/edit/', views.flower_edit, name='flower_edit'),
    path('flowers/<int:pk>/delete/', views.flower_delete, name='flower_delete'),
    path('orders/', views.order_list, name='order_list'),
    path('orders/<int:pk>/', views.order_detail, name='order_detail'),
    path('orders/<int:pk>/status/', views.order_update_status, name='order_update_status'),
    path('users/', views.user_list, name='user_list'),
    path('reviews/', views.review_list, name='review_list'),
]
