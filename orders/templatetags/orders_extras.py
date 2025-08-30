from django import template

register = template.Library()

# Multiply two numbers (for quantity * price)
@register.filter
def multiply(value, arg):
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0


# Calculate cart total from "items"
@register.filter
def cart_total(items):
    """
    items should be a queryset/list of cart items
    Each item must have 'quantity' and 'product.price'
    """
    total = 0
    try:
        for item in items:
            total += item.quantity * item.product.price
    except Exception:
        pass
    return total
