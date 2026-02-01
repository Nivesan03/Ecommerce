// Main JavaScript for flexy E-commerce Site

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Add to cart functionality
    const addToCartButtons = document.querySelectorAll('.add-to-cart');
    addToCartButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            const productId = this.getAttribute('data-product-id');
            addToCart(productId, this);
        });
    });

    // Wishlist toggle functionality
    const wishlistButtons = document.querySelectorAll('.wishlist-toggle');
    wishlistButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            const productId = this.getAttribute('data-product-id');
            toggleWishlist(productId, this);
        });
    });

    // Search functionality
    const searchForm = document.querySelector('form.d-flex');
    if (searchForm) {
        searchForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const searchQuery = this.querySelector('input[type="search"]').value;
            if (searchQuery.trim()) {
                window.location.href = `/products/?search=${encodeURIComponent(searchQuery)}`;
            }
        });
    }
});

// Add to cart function
function addToCart(productId, button) {
    const originalText = button.innerHTML;
    button.innerHTML = '<span class="loading"></span>';
    button.disabled = true;

    fetch(`/cart/add/${productId}/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        },
        body: JSON.stringify({
            'quantity': 1
        })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        if (data.success) {
            // Update cart count in navbar
            updateCartCount(data.cart_count);

            // Show success message
            showMessage('Product added to cart! Redirecting...', 'success');

            // Change button temporarily and redirect to cart page
            button.innerHTML = '<i class="fas fa-check"></i>';

            // Redirect to cart page after short delay
            setTimeout(() => {
                window.location.href = '/cart/';
            }, 1000);
        } else {
            showMessage(data.message || 'Error adding product to cart', 'error');
            button.innerHTML = originalText;
            button.disabled = false;
        }
    })
    .catch(error => {
        console.error('Cart Error:', error);
        showMessage('Network error: Unable to add product to cart. Please try again.', 'error');
        button.innerHTML = originalText;
        button.disabled = false;
    });
}

// Update cart count in navbar
function updateCartCount(count) {
    const cartBadges = document.querySelectorAll('.cart-count');
    cartBadges.forEach(badge => {
        badge.textContent = count;
        if (count > 0) {
            badge.style.display = 'inline';
        } else {
            badge.style.display = 'none';
        }
    });

    // Fallback for old selector
    const cartBadge = document.querySelector('.navbar-nav .nav-link .badge');
    if (cartBadge && !cartBadge.classList.contains('wishlist-count')) {
        cartBadge.textContent = count;
        if (count > 0) {
            cartBadge.style.display = 'inline';
        } else {
            cartBadge.style.display = 'none';
        }
    }
}

// Update wishlist count in navbar
function updateWishlistCount(count) {
    const wishlistBadges = document.querySelectorAll('.wishlist-count');
    wishlistBadges.forEach(badge => {
        badge.textContent = count;
        if (count > 0) {
            badge.style.display = 'inline';
        } else {
            badge.style.display = 'none';
        }
    });
}

// Show message function
function showMessage(message, type) {
    const alertClass = type === 'success' ? 'alert-success' : 'alert-danger';
    const alertHtml = `
        <div class="alert ${alertClass} alert-dismissible fade show position-fixed" 
             style="top: 20px; right: 20px; z-index: 9999; min-width: 300px;" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    document.body.insertAdjacentHTML('beforeend', alertHtml);
    
    // Auto-dismiss after 3 seconds
    setTimeout(() => {
        const alert = document.querySelector('.alert.position-fixed');
        if (alert) {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }
    }, 3000);
}

// Toggle wishlist function
function toggleWishlist(productId, button) {
    const icon = button.querySelector('i');
    const originalClass = icon.className;

    icon.className = 'fas fa-spinner fa-spin';
    button.disabled = true;

    fetch(`/wishlist/toggle/${productId}/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        if (data.success) {
            // Update wishlist count
            updateWishlistCount(data.wishlist_count);

            // Show message and redirect
            if (data.in_wishlist) {
                showMessage(data.message + ' Redirecting to wishlist...', 'success');
            } else {
                showMessage(data.message + ' Redirecting to wishlist...', 'success');
            }

            // Update button state temporarily
            if (data.in_wishlist) {
                icon.className = 'fas fa-heart';
                button.classList.remove('btn-outline-danger');
                button.classList.add('btn-danger');
            } else {
                icon.className = 'far fa-heart';
                button.classList.remove('btn-danger');
                button.classList.add('btn-outline-danger');
            }

            // Redirect to wishlist page after short delay
            setTimeout(() => {
                window.location.href = '/wishlist/';
            }, 1000);
        } else {
            icon.className = originalClass;
            showMessage(data.message || 'Error updating wishlist', 'error');
        }
        button.disabled = false;
    })
    .catch(error => {
        console.error('Wishlist Error:', error);
        icon.className = originalClass;
        button.disabled = false;
        showMessage('Network error: Unable to update wishlist. Please try again.', 'error');
    });
}

// Duplicate function removed - using the first showMessage function above

// Duplicate functions removed - using the first updateCartCount and updateWishlistCount functions above

// Get CSRF token from meta tag or cookie
function getCookie(name) {
    // First try to get from meta tag
    if (name === 'csrftoken') {
        const metaTag = document.querySelector('meta[name="csrf-token"]');
        if (metaTag) {
            return metaTag.getAttribute('content');
        }
    }

    // Fallback to cookie method
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Smooth scrolling for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Image lazy loading fallback
function lazyLoadImages() {
    const images = document.querySelectorAll('img[data-src]');
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });

    images.forEach(img => imageObserver.observe(img));
}

// Initialize lazy loading if supported
if ('IntersectionObserver' in window) {
    lazyLoadImages();
}
