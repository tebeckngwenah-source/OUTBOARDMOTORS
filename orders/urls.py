# orders/urls.py

from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('cart/', views.cart_view, name='cart'),
    path('add/<int:motor_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove/<int:motor_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('update/<int:motor_id>/', views.update_cart, name='update_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('success/<str:order_number>/', views.order_success, name='order_success'),
]