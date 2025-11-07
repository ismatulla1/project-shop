from django.urls import path
from . import views

app_name = 'shop'  

urlpatterns = [
    path('', views.product_list, name='product_list'),  
    # path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('category/<slug:slug>/', views.category_products, name='category_products'), 
    path('product/<int:pk>/', views.product_detail, name='product_detail'),  
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'), 
    path('cart/', views.cart_view, name='cart_view'), 
]

