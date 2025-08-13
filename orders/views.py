from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Order
from products.models import Product
from .serializers import OrderSerializer


@api_view(['GET'])
def order_list(request):
    orders = Order.objects.all()
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def checkout(request):
    user = request.user  # in production, use authentication
    product_id = request.data.get('product_id')
    quantity = int(request.data.get('quantity', 1))

    product = get_object_or_404(Product, id=product_id)

    if product.stock < quantity:
        return Response({"error": "Not enough stock"}, status=status.HTTP_400_BAD_REQUEST)

    total_price = product.price * quantity

    # Dummy payment success simulation
    payment_success = True
    if payment_success:
        product.stock -= quantity
        product.save()
        order = Order.objects.create(
            user=user,
            product=product,
            quantity=quantity,
            total_price=total_price,
            status="Paid"
        )
        return Response({"message": "Order placed successfully", "order_id": order.id})
    else:
        return Response({"error": "Payment failed"}, status=status.HTTP_400_BAD_REQUEST)
