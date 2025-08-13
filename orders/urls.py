from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list, name='order-list'),      # GET /api/orders/
    path('checkout/', views.checkout, name='checkout'), # POST /api/orders/checkout/
]
