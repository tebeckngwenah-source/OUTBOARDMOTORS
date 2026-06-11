# orders/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from motors.models import Motor
from .models import Order, OrderItem, ContactMessage
import json


def cart_view(request):
    """Display shopping cart"""
    cart = request.session.get('cart', {})
    cart_items = []
    subtotal = 0

    for motor_id, item_data in cart.items():
        try:
            motor = Motor.objects.select_related('brand').prefetch_related('images').get(
                id=int(motor_id),
                is_available=True
            )
            item_total = motor.price * item_data['quantity']
            subtotal += item_total
            cart_items.append({
                'motor': motor,
                'quantity': item_data['quantity'],
                'item_total': item_total,
            })
        except Motor.DoesNotExist:
            continue

    # Shipping estimate
    shipping = 0  # Free shipping or calculated later
    total = subtotal + shipping

    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping': shipping,
        'total': total,
        'cart_count': sum(i['quantity'] for i in cart_items),
    }
    return render(request, 'orders/cart.html', context)


def add_to_cart(request, motor_id):
    """Add motor to cart session"""
    motor = get_object_or_404(Motor, id=motor_id, is_available=True)
    cart = request.session.get('cart', {})
    motor_key = str(motor_id)

    if motor_key in cart:
        cart[motor_key]['quantity'] += 1
    else:
        cart[motor_key] = {
            'quantity': 1,
            'price': str(motor.price),
        }

    request.session['cart'] = cart
    request.session.modified = True

    messages.success(
        request,
        f'{motor.brand.name} {motor.model_name} has been added to your cart.'
    )
    return redirect('orders:cart')


def remove_from_cart(request, motor_id):
    """Remove motor from cart"""
    cart = request.session.get('cart', {})
    motor_key = str(motor_id)

    if motor_key in cart:
        del cart[motor_key]
        request.session['cart'] = cart
        request.session.modified = True
        messages.success(request, 'Item removed from your cart.')

    return redirect('orders:cart')


def update_cart(request, motor_id):
    """Update quantity in cart"""
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        motor_key = str(motor_id)
        quantity = int(request.POST.get('quantity', 1))

        if quantity < 1:
            if motor_key in cart:
                del cart[motor_key]
        else:
            if motor_key in cart:
                cart[motor_key]['quantity'] = quantity

        request.session['cart'] = cart
        request.session.modified = True

    return redirect('orders:cart')


def checkout(request):
    """Checkout page - collect customer info"""
    cart = request.session.get('cart', {})

    if not cart:
        messages.error(request, 'Your cart is empty. Please add a motor first.')
        return redirect('motors:motor_list')

    # Build cart items with real prices from DB
    cart_items = []
    subtotal = 0

    for motor_id, item_data in cart.items():
        try:
            motor = Motor.objects.select_related('brand').get(
                id=int(motor_id),
                is_available=True
            )
            item_total = motor.price * item_data['quantity']
            subtotal += item_total
            cart_items.append({
                'motor': motor,
                'quantity': item_data['quantity'],
                'item_total': item_total,
            })
        except Motor.DoesNotExist:
            continue

    total = subtotal

    if request.method == 'POST':
        # Collect form data
        first_name      = request.POST.get('first_name', '').strip()
        last_name       = request.POST.get('last_name', '').strip()
        email           = request.POST.get('email', '').strip()
        phone           = request.POST.get('phone', '').strip()
        address         = request.POST.get('address', '').strip()
        city            = request.POST.get('city', '').strip()
        state_province  = request.POST.get('state_province', '').strip()
        zip_code        = request.POST.get('zip_postal_code', '').strip()
        country         = request.POST.get('country', '').strip()
        payment_method  = request.POST.get('payment_method', '').strip()
        notes           = request.POST.get('notes', '').strip()

        # Validate required fields
        errors = []
        if not first_name:  errors.append('First name is required.')
        if not last_name:   errors.append('Last name is required.')
        if not email:       errors.append('Email address is required.')
        if not phone:       errors.append('Phone number is required.')
        if not address:     errors.append('Delivery address is required.')
        if not city:        errors.append('City is required.')
        if not zip_code:    errors.append('ZIP / Postal code is required.')
        if not country:     errors.append('Country is required.')
        if not payment_method: errors.append('Please select a payment method.')

        if errors:
            for error in errors:
                messages.error(request, error)
        else:
            # Create the order
            order = Order.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                address=address,
                city=city,
                state_province=state_province,
                zip_postal_code=zip_code,
                country=country,
                payment_method=payment_method,
                notes=notes,
                total_amount=total,
                status='pending',
            )

            # Create order items
            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    motor=item['motor'],
                    quantity=item['quantity'],
                    price_at_purchase=item['motor'].price,
                )

            # Clear cart
            request.session['cart'] = {}
            request.session.modified = True

            # Redirect to success page
            return redirect('orders:order_success', order_number=order.order_number)

    context = {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'total': total,
        'PAYMENT_CHOICES': Order.PAYMENT_CHOICES,
    }
    return render(request, 'orders/checkout.html', context)


def order_success(request, order_number):
    """Order confirmation page"""
    order = get_object_or_404(Order, order_number=order_number)
    return render(request, 'orders/order_success.html', {'order': order})