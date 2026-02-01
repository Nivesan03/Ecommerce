from .models import Cart


def cart_context(request):
    """
    Context processor to make cart information available in all templates
    """
    cart = None
    cart_items_count = 0
    cart_total = 0
    
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            cart_items_count = cart.total_items
            cart_total = cart.total_price
        except Cart.DoesNotExist:
            pass
    else:
        # For anonymous users, use session
        session_key = request.session.session_key
        if session_key:
            try:
                cart = Cart.objects.get(session_key=session_key)
                cart_items_count = cart.total_items
                cart_total = cart.total_price
            except Cart.DoesNotExist:
                pass
    
    return {
        'cart': cart,
        'cart_items_count': cart_items_count,
        'cart_total': cart_total,
    }
