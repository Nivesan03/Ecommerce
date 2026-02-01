from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Product, Category


def product_list(request):
    """Product listing page"""
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.filter(is_active=True)

    # Filter by category
    category_slug = request.GET.get('category')
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        products = products.filter(name__icontains=search_query)

    # Pagination
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Get wishlist items for current user/session
    wishlist_product_ids = []
    if request.user.is_authenticated:
        from wishlist.models import Wishlist, WishlistItem
        try:
            wishlist = Wishlist.objects.get(user=request.user)
            wishlist_product_ids = list(wishlist.items.values_list('product_id', flat=True))
        except Wishlist.DoesNotExist:
            pass
    else:
        # For anonymous users, check session-based wishlist
        if request.session.session_key:
            from wishlist.models import Wishlist, WishlistItem
            try:
                wishlist = Wishlist.objects.get(session_key=request.session.session_key)
                wishlist_product_ids = list(wishlist.items.values_list('product_id', flat=True))
            except Wishlist.DoesNotExist:
                pass

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'wishlist_product_ids': wishlist_product_ids,
    }
    return render(request, 'products/product_list.html', context)


def product_detail(request, slug):
    """Product detail page"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(id=product.id)[:4]

    # Check if product is in user's wishlist
    in_wishlist = False
    if request.user.is_authenticated:
        from wishlist.models import Wishlist, WishlistItem
        try:
            wishlist = Wishlist.objects.get(user=request.user)
            in_wishlist = WishlistItem.objects.filter(wishlist=wishlist, product=product).exists()
        except Wishlist.DoesNotExist:
            pass
    else:
        # For anonymous users, check session-based wishlist
        if request.session.session_key:
            from wishlist.models import Wishlist, WishlistItem
            try:
                wishlist = Wishlist.objects.get(session_key=request.session.session_key)
                in_wishlist = WishlistItem.objects.filter(wishlist=wishlist, product=product).exists()
            except Wishlist.DoesNotExist:
                pass

    context = {
        'product': product,
        'related_products': related_products,
        'in_wishlist': in_wishlist,
    }
    return render(request, 'products/product_detail.html', context)


def category_detail(request, slug):
    """Category detail page"""
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = Product.objects.filter(category=category, is_active=True).order_by('-created_at')

    # Get wishlist items for current user/session
    wishlist_product_ids = []
    if request.user.is_authenticated:
        from wishlist.models import Wishlist, WishlistItem
        try:
            wishlist = Wishlist.objects.get(user=request.user)
            wishlist_product_ids = list(wishlist.items.values_list('product_id', flat=True))
        except Wishlist.DoesNotExist:
            pass
    else:
        # For anonymous users, check session-based wishlist
        if request.session.session_key:
            from wishlist.models import Wishlist, WishlistItem
            try:
                wishlist = Wishlist.objects.get(session_key=request.session.session_key)
                wishlist_product_ids = list(wishlist.items.values_list('product_id', flat=True))
            except Wishlist.DoesNotExist:
                pass

    context = {
        'category': category,
        'products': products,
        'wishlist_product_ids': wishlist_product_ids,
    }
    return render(request, 'products/category_detail.html', context)
