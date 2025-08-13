from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list),
    path('create/', views.product_create),
    path('update/', views.product_update),
    path('delete/', views.product_delete),
]
