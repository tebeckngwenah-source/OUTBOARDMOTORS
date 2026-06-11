# motors/context_processors.py

from .models import Brand


def cart_context(request):
    """Make cart count and nav brands available in all templates"""
    cart = request.session.get('cart', {})
    cart_count = sum(item['quantity'] for item in cart.values())

    # Get brands for navigation
    try:
        nav_brands = Brand.objects.all().order_by('order', 'name')
    except Exception:
        nav_brands = []

    return {
        'cart_count': cart_count,
        'cart': cart,
        'nav_brands': nav_brands,
    }