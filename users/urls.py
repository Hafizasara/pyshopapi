from django.urls import path
from . import views
from .views import register


urlpatterns = [
    path('register/', views.register, name='register'),
    path('', views.user_list, name='user-list'),  # Handles GET /api/users/
]
