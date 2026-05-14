from django.urls import path
from .views import *

urlpatterns = [

    path('products/', product_list, name='product_list'),

    path('create/', create_product, name='create_product'),

    path('edit/<int:pk>/', edit_product, name='edit_product'),

    path('delete/<int:pk>/', delete_product, name='delete_product'),
]