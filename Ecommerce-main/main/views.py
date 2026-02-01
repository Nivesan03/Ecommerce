from django.shortcuts import render
from products.models import Category, Product


def home(request):
    """Homepage view"""
    categories = Category.objects.filter(is_active=True).exclude(name="Featured")[:8]  # Get 8 categories for the grid, excluding Featured
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:8]

    context = {
        'categories': categories,
        'featured_products': featured_products,
    }
    return render(request, 'main/home.html', context)


def women_fashion(request):
    """Women's fashion page"""
    # Get women's fashion categories
    women_categories = Category.objects.filter(
        name__icontains='women',
        is_active=True
    ).order_by('name')

    # Get featured women's products
    featured_products = Product.objects.filter(
        category__name__icontains='women',
        is_featured=True,
        is_active=True
    )[:8]

    # Get new arrivals (latest products in women's categories)
    new_arrivals = Product.objects.filter(
        category__name__icontains='women',
        is_active=True
    ).order_by('-created_at')[:8]

    # Get all women's products for different sections
    all_women_products = Product.objects.filter(
        category__name__icontains='women',
        is_active=True
    )

    context = {
        'women_categories': women_categories,
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'all_women_products': all_women_products,
    }
    return render(request, 'main/women_fashion.html', context)


def men_fashion(request):
    """Men's fashion page"""
    # Get men's fashion categories
    men_categories = Category.objects.filter(
        name__icontains='men',
        is_active=True
    ).order_by('name')

    # Get featured men's products
    featured_products = Product.objects.filter(
        category__name__icontains='men',
        is_featured=True,
        is_active=True
    )[:8]

    # Get new arrivals (latest products in men's categories)
    new_arrivals = Product.objects.filter(
        category__name__icontains='men',
        is_active=True
    ).order_by('-created_at')[:8]

    # Get all men's products for different sections
    all_men_products = Product.objects.filter(
        category__name__icontains='men',
        is_active=True
    )

    context = {
        'men_categories': men_categories,
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'all_men_products': all_men_products,
    }
    return render(request, 'main/men_fashion.html', context)


def kids_fashion(request):
    """Kids fashion page"""
    # Get kids fashion categories
    kids_categories = Category.objects.filter(
        name__icontains='kids',
        is_active=True
    ).order_by('name')

    # Get featured kids products
    featured_products = Product.objects.filter(
        category__name__icontains='kids',
        is_featured=True,
        is_active=True
    )[:8]

    # Get new arrivals (latest products in kids categories)
    new_arrivals = Product.objects.filter(
        category__name__icontains='kids',
        is_active=True
    ).order_by('-created_at')[:8]

    # Get all kids products for different sections
    all_kids_products = Product.objects.filter(
        category__name__icontains='kids',
        is_active=True
    )

    context = {
        'kids_categories': kids_categories,
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'all_kids_products': all_kids_products,
    }
    return render(request, 'main/kids_fashion.html', context)


def skincare(request):
    """Skincare page"""
    # Get skincare categories
    skincare_categories = Category.objects.filter(
        name__icontains='skincare',
        is_active=True
    ).order_by('name')

    # Get featured skincare products
    featured_products = Product.objects.filter(
        category__name__icontains='skincare',
        is_featured=True,
        is_active=True
    )[:8]

    # Get new arrivals (latest products in skincare categories)
    new_arrivals = Product.objects.filter(
        category__name__icontains='skincare',
        is_active=True
    ).order_by('-created_at')[:8]

    # Get all skincare products for different sections
    all_skincare_products = Product.objects.filter(
        category__name__icontains='skincare',
        is_active=True
    )

    context = {
        'skincare_categories': skincare_categories,
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'all_skincare_products': all_skincare_products,
    }
    return render(request, 'main/skincare.html', context)


def electronics(request):
    """Electronics page"""
    # Get electronics categories
    electronics_categories = Category.objects.filter(
        name__icontains='electronics',
        is_active=True
    ).order_by('name')

    # Get featured electronics products
    featured_products = Product.objects.filter(
        category__name__icontains='electronics',
        is_featured=True,
        is_active=True
    )[:8]

    # Get new arrivals (latest products in electronics categories)
    new_arrivals = Product.objects.filter(
        category__name__icontains='electronics',
        is_active=True
    ).order_by('-created_at')[:8]

    # Get all electronics products for different sections
    all_electronics_products = Product.objects.filter(
        category__name__icontains='electronics',
        is_active=True
    )

    context = {
        'electronics_categories': electronics_categories,
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'all_electronics_products': all_electronics_products,
    }
    return render(request, 'main/electronics.html', context)


def home_decoration(request):
    """Home Decoration page"""
    # Get home decoration categories
    home_decoration_categories = Category.objects.filter(
        name__icontains='home decoration',
        is_active=True
    ).order_by('name')

    # Get featured home decoration products
    featured_products = Product.objects.filter(
        category__name__icontains='home decoration',
        is_featured=True,
        is_active=True
    )[:8]

    # Get new arrivals (latest products in home decoration categories)
    new_arrivals = Product.objects.filter(
        category__name__icontains='home decoration',
        is_active=True
    ).order_by('-created_at')[:8]

    # Get all home decoration products for different sections
    all_home_decoration_products = Product.objects.filter(
        category__name__icontains='home decoration',
        is_active=True
    )

    context = {
        'home_decoration_categories': home_decoration_categories,
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'all_home_decoration_products': all_home_decoration_products,
    }
    return render(request, 'main/home_decoration.html', context)


def test_csrf(request):
    """Test CSRF token functionality"""
    return render(request, 'test_csrf.html')
