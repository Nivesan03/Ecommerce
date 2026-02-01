from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from products.models import Product
from cart.models import Cart, CartItem

User = get_user_model()


class Command(BaseCommand):
    help = 'Create a test cart with sample items'

    def add_arguments(self, parser):
        parser.add_argument(
            '--user',
            type=str,
            help='Username to create cart for (optional, creates anonymous cart if not provided)',
        )

    def handle(self, *args, **options):
        self.stdout.write('Creating test cart...')

        # Get or create user if specified
        user = None
        if options['user']:
            try:
                user = User.objects.get(username=options['user'])
                self.stdout.write(f'Using user: {user.username}')
            except User.DoesNotExist:
                self.stdout.write(self.style.ERROR(f'User {options["user"]} not found'))
                return

        # Create cart
        if user:
            cart, created = Cart.objects.get_or_create(user=user)
        else:
            # Create anonymous cart with a dummy session key
            cart, created = Cart.objects.get_or_create(
                session_key='test_session_123',
                defaults={'user': None}
            )

        if created:
            self.stdout.write('Created new cart')
        else:
            self.stdout.write('Using existing cart')
            # Clear existing items
            cart.items.all().delete()
            self.stdout.write('Cleared existing cart items')

        # Get products
        try:
            headphones = Product.objects.get(slug='wireless-noise-cancelling-headphones')
            wallet = Product.objects.get(slug='classic-leather-wallet')
            tshirt = Product.objects.get(slug='organic-cotton-t-shirt')
            assistant = Product.objects.get(slug='smart-home-assistant')
        except Product.DoesNotExist as e:
            self.stdout.write(self.style.ERROR(f'Product not found: {e}'))
            self.stdout.write('Please run "python manage.py populate_sample_data" first')
            return

        # Add items to cart
        cart_items = [
            (headphones, 1),
            (wallet, 2),
            (tshirt, 1),
            (assistant, 1),
        ]

        for product, quantity in cart_items:
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                product=product,
                defaults={'quantity': quantity}
            )
            if not created:
                cart_item.quantity = quantity
                cart_item.save()
            
            self.stdout.write(f'Added {quantity}x {product.name} to cart')

        self.stdout.write(self.style.SUCCESS('Test cart created successfully!'))
        self.stdout.write(f'Cart has {cart.total_items} items worth ${cart.total_price}')
        self.stdout.write('Visit http://127.0.0.1:8000/cart/ to see the cart')
