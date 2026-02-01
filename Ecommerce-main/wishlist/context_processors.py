from .models import Wishlist


def wishlist_context(request):
    """
    Context processor to make wishlist information available in all templates
    """
    wishlist = None
    wishlist_items_count = 0
    
    if request.user.is_authenticated:
        try:
            wishlist = Wishlist.objects.get(user=request.user)
            wishlist_items_count = wishlist.total_items
        except Wishlist.DoesNotExist:
            pass
    else:
        # For anonymous users, use session
        session_key = request.session.session_key
        if session_key:
            try:
                wishlist = Wishlist.objects.get(session_key=session_key)
                wishlist_items_count = wishlist.total_items
            except Wishlist.DoesNotExist:
                pass
    
    return {
        'wishlist': wishlist,
        'wishlist_items_count': wishlist_items_count,
    }
