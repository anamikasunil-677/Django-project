from .models import CartItem


def cart_item_count(request):
    cart = request.session.get('cart', {})
    count = sum(cart.values())  # total quantity of items
    return {'cart_item_count': count}

