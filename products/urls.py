from django.urls import path
from . import views
from .views import product_page


urlpatterns = [
    path('', views.product_list),
    path('shop/', product_page, name='shop'),
    path('create/', views.product_create),
    path('update/', views.product_update),
    path('delete/', views.product_delete),
]
