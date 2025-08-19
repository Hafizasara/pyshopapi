"""
URL configuration for pyshopapi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# pyshopapi/urls.py
from users.forms import AuthenticationForm, EmailAuthenticationForm  # <-- use the exact class name
from django.contrib import admin
from django.urls import path, include
from products.views import shop_page
from orders.views import order_history, place_order_ui
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('users.urls')),
    path('api/products/', include('products.urls')),
    path('api/orders/', include('orders.urls')),
    path('shop/', shop_page, name='shop'),
    path('orders/history/', order_history, name='order_history'),
    path('orders/place/', place_order_ui, name='place_order_ui'),
    path('accounts/login/', auth_views.LoginView.as_view(authentication_form=EmailAuthenticationForm, template_name='auth/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', shop_page),
]
