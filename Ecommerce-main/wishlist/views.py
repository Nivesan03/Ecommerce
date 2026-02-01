from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import Wishlist, WishlistItem
from products.models import Product
import json


def get_or_create_wishlist(request):
    """Get or create wishlist for user or session"""
    if request.user.is_authenticated:
        wishlist, created = Wishlist.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        wishlist, created = Wishlist.objects.get_or_create(session_key=request.session.session_key)
    return wishlist


def wishlist_detail(request):
    """Wishlist detail page"""
    wishlist = get_or_create_wishlist(request)
    context = {
        'wishlist': wishlist,
    }
    return render(request, 'wishlist/wishlist_detail.html', context)


@require_POST
def add_to_wishlist(request, product_id):
    """Add product to wishlist"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    wishlist = get_or_create_wishlist(request)

    wishlist_item, created = WishlistItem.objects.get_or_create(
        wishlist=wishlist,
        product=product
    )

    if request.content_type == 'application/json':
        if created:
            return JsonResponse({
                'success': True,
                'added': True,
                'wishlist_count': wishlist.total_items,
                'message': f'{product.name} added to wishlist'
            })
        else:
            return JsonResponse({
                'success': True,
                'added': False,
                'wishlist_count': wishlist.total_items,
                'message': f'{product.name} is already in your wishlist'
            })
    else:
        if created:
            messages.success(request, f'{product.name} added to wishlist')
        else:
            messages.info(request, f'{product.name} is already in your wishlist')
        return redirect('wishlist:wishlist_detail')


def remove_from_wishlist(request, item_id):
    """Remove item from wishlist"""
    wishlist = get_or_create_wishlist(request)
    wishlist_item = get_object_or_404(WishlistItem, id=item_id, wishlist=wishlist)
    product_name = wishlist_item.product.name
    wishlist_item.delete()

    if request.content_type == 'application/json':
        return JsonResponse({
            'success': True,
            'wishlist_count': wishlist.total_items,
            'message': f'{product_name} removed from wishlist'
        })
    else:
        messages.success(request, f'{product_name} removed from wishlist')
        return redirect('wishlist:wishlist_detail')


def toggle_wishlist(request, product_id):
    """Toggle product in wishlist (add if not present, remove if present)"""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'Method not allowed'}, status=405)

    product = get_object_or_404(Product, id=product_id, is_active=True)
    wishlist = get_or_create_wishlist(request)

    try:
        wishlist_item = WishlistItem.objects.get(wishlist=wishlist, product=product)
        wishlist_item.delete()
        in_wishlist = False
        message = f'{product.name} removed from wishlist'
    except WishlistItem.DoesNotExist:
        WishlistItem.objects.create(wishlist=wishlist, product=product)
        in_wishlist = True
        message = f'{product.name} added to wishlist'

    # Always return JSON response for AJAX requests
    return JsonResponse({
        'success': True,
        'in_wishlist': in_wishlist,
        'wishlist_count': wishlist.total_items,
        'message': message
    })
