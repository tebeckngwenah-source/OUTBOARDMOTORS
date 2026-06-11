# motors/urls.py

from django.urls import path
from . import views

app_name = 'motors'

urlpatterns = [
    path('', views.motor_list, name='motor_list'),
    path('<slug:slug>/', views.motor_detail, name='motor_detail'),
]