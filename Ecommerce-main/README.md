# Flexy E-commerce Platform

A modern, responsive e-commerce platform built with Django, featuring a clean design and comprehensive shopping functionality.

## 🚀 Features

### 🛍️ Shopping Experience
- **Product Catalog**: Browse products by categories (Women, Men, Kids, Skincare, Home Decoration, Electronics)
- **Product Search**: Advanced search functionality with filters
- **Product Details**: Detailed product pages with images and descriptions
- **Shopping Cart**: Add/remove items with real-time updates
- **Wishlist**: Save favorite products for later
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices

### 🎨 Design Features
- **Modern UI**: Clean, professional design with Bootstrap 5
- **Compact Layout**: Optimized for efficient space usage
- **Interactive Elements**: Smooth animations and transitions
- **Category-Specific Images**: Relevant product images for each category
- **Carousel Showcase**: Featured collections and promotions

### 🔧 Technical Features
- **Django Framework**: Robust backend with Python
- **SQLite Database**: Lightweight database for development
- **AJAX Functionality**: Seamless cart and wishlist operations
- **CSRF Protection**: Secure form handling
- **Session Management**: Support for both authenticated and anonymous users
- **Image Management**: Automated product image handling

## 📦 Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ecom
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Load sample data**
   ```bash
   python manage.py populate_products
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Open your browser and go to `http://localhost:8000`
   - Admin panel: `http://localhost:8000/admin`

## 🏗️ Project Structure

```
ecom/
├── ecommerce_backend/     # Main Django project settings
├── main/                  # Home page and main views
├── products/              # Product catalog functionality
├── cart/                  # Shopping cart functionality
├── wishlist/              # Wishlist functionality
├── static/                # CSS, JS, and static assets
├── templates/             # HTML templates
├── media/                 # User-uploaded files
└── manage.py             # Django management script
```

## 🛠️ Key Components

### Models
- **Product**: Product information and details
- **Category**: Product categorization
- **Cart & CartItem**: Shopping cart functionality
- **Wishlist & WishlistItem**: Wishlist functionality

### Views
- **Product Views**: List, detail, and category views
- **Cart Views**: Add, remove, update cart items
- **Wishlist Views**: Toggle wishlist items
- **Main Views**: Home page and category showcases

### Templates
- **Responsive Design**: Mobile-first approach
- **Component-based**: Reusable template components
- **SEO Optimized**: Proper meta tags and structure

## 🎯 Usage

### For Customers
1. **Browse Products**: Navigate through categories or use search
2. **Add to Cart**: Click "Add to Cart" to add items (redirects to cart)
3. **Manage Wishlist**: Click heart icon to save favorites (redirects to wishlist)
4. **View Cart**: Review items and quantities
5. **Checkout**: Process orders (checkout functionality can be extended)

### For Administrators
1. **Admin Panel**: Manage products, categories, and orders
2. **Product Management**: Add/edit products with images
3. **Category Management**: Organize product categories
4. **User Management**: Handle customer accounts

## 🔧 Customization

### Adding New Categories
1. Create category in admin panel
2. Add category-specific templates if needed
3. Update navigation menus

### Styling Changes
- Edit `static/css/style.css` for custom styles
- Modify templates in `templates/` directory
- Update Bootstrap classes as needed

### Functionality Extensions
- Add payment processing
- Implement order management
- Add user reviews and ratings
- Integrate shipping calculations

## 🚀 Deployment

### Environment Variables
Create a `.env` file with:
```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=your-domain.com
```

### Production Considerations
- Use PostgreSQL or MySQL for production database
- Configure static file serving (WhiteNoise or CDN)
- Set up proper logging
- Configure email backend
- Implement caching (Redis/Memcached)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the GitHub repository
- Check the documentation
- Review the code comments for implementation details

## 🎉 Acknowledgments

- Bootstrap for the responsive framework
- Django community for the excellent framework
- Unsplash for product images
- Font Awesome for icons

---

**Flexy E-commerce Platform** - Built with ❤️ using Django
