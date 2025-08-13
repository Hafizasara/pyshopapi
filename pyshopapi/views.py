# pyshopapi/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from products.models import Product
from products.serializers import ProductSerializer

@api_view(['GET'])
def home(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response({
        "products": serializer.data,
        "checkout_url": "/api/orders/checkout/"
    })
