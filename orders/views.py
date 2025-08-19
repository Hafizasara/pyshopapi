from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404, redirect, render
from .models import Order
from products.models import Product
from .serializers import OrderSerializer
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from decimal import Decimal

@login_required
def order_history(request):
    my_orders = (Order.objects
                 .filter(user=request.user)
                 .select_related('product')
                 .order_by('-id'))
    return render(request, 'orders/history.html', {'orders': my_orders})

@login_required
def place_order_ui(request):
    if request.method != 'POST':
        return redirect('shop')

    product_id = request.POST.get('product_id')
    quantity = int(request.POST.get('quantity', 1))

    product = get_object_or_404(Product, id=product_id)

    if quantity < 1:
        messages.error(request, 'Quantity must be at least 1.')
        return redirect('shop')

    if product.stock < quantity:
        messages.error(request, 'Not enough stock.')
        return redirect('shop')

    total_price = Decimal(product.price) * quantity

    # replicate your API checkout logic on the server-side for a smooth UX
    product.stock -= quantity
    product.save()
    Order.objects.create(
        user=request.user,
        product=product,
        quantity=quantity,
        total_price=total_price,
        status="Paid"
    )
    messages.success(request, f'Order placed for {product.name} (x{quantity}).')
    return redirect('order_history')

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
