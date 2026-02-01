from django.core.management.base import BaseCommand
from products.models import Product, Category
import requests
from django.core.files.base import ContentFile


class Command(BaseCommand):
    help = 'Assign relevant category-appropriate images to products'

    def handle(self, *args, **options):
        self.stdout.write('Assigning relevant category-appropriate images...')

        # KIDS PRODUCTS - Relevant children's items with unique images
        kids_relevant_images = {
            # Kids Bags & School Items - All different bag/school images
            'kids-messenger-bag': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # School messenger bag
            'baby-changing-bag': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Baby changing bag
            'kids-sports-bag': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Sports duffel bag
            'baby-stroller-bag': 'https://images.unsplash.com/photo-1522771930-78848d9293e8?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Baby stroller accessories
            'kids-art-supply-bag': 'https://images.unsplash.com/photo-1513475382585-d06e58bcb0e0?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Art supplies bag
            'baby-carrier-bag': 'https://images.unsplash.com/photo-1515488042361-ee00e0ddd4e4?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Baby carrier bag
            'kids-travel-suitcase': 'https://images.unsplash.com/photo-1488646953014-85cb44e25828?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kids travel suitcase
            'baby-diaper-bag': 'https://images.unsplash.com/photo-1567401893414-76b7b1e5a7a5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Diaper bag
            'kids-lunch-box': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kids lunch box
            'kids-school-backpack-main': 'https://images.unsplash.com/photo-1622560480605-d83c853bc5c3?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Main school backpack
            'school-backpack': 'https://images.unsplash.com/photo-1581833971358-2c8b550f87b3?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Different school backpack

            # Kids Clothing - All different clothing items
            'school-shoes': 'https://images.unsplash.com/photo-1549298916-b41d501d3772?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kids school shoes
            'navy-cardigan': 'https://images.unsplash.com/photo-1434389677669-e08b4cac3105?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Navy cardigan
            'white-button-shirt': 'https://images.unsplash.com/photo-1503341504253-dff4815485f1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # White button shirt
            'plaid-skirt': 'https://images.unsplash.com/photo-1518831959646-742c3a14ebf7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Plaid school skirt
            'soccer-uniform': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Soccer uniform
            'dance-leotard': 'https://images.unsplash.com/photo-1564257577-2d5d8b3c9c1e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Dance leotard
            'rain-jacket': 'https://images.unsplash.com/photo-1503944583220-79d8926ad5e2?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kids rain jacket
            'swimming-suit': 'https://images.unsplash.com/photo-1571945153237-4929e783af4a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kids swimsuit
            'athletic-shorts': 'https://images.unsplash.com/photo-1506629905607-c52b1f0e8e8e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Athletic shorts
            'kids-hoodie-jacket': 'https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kids hoodie
            'leggings-set': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kids leggings
            'striped-long-sleeve': 'https://images.unsplash.com/photo-1542272604-787c3835535d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Striped long sleeve
            'denim-overalls': 'https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Denim overalls
            'cartoon-character-t-shirt': 'https://images.unsplash.com/photo-1583496661160-fb5886a13d24?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Character t-shirt
            'school-dress': 'https://images.unsplash.com/photo-1566479179817-c0b5b4b4b1e5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # School dress
            'school-polo-shirt': 'https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # School polo
            'sports-jersey': 'https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Sports jersey
            'active-play-shorts': 'https://images.unsplash.com/photo-1595777457583-95e059d581b8?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Play shorts
            'comfortable-jeans': 'https://images.unsplash.com/photo-1475178626620-a4d074967452?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kids jeans
            'rainbow-t-shirt': 'https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Rainbow t-shirt
        }

        # HOME DECORATION - Relevant home items with unique furniture/decor images
        home_relevant_images = {
            # Outdoor & Garden Items - All different outdoor/garden images
            'wind-chimes': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Wind chimes
            'outdoor-storage-box': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Outdoor storage
            'solar-garden-lights': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Solar lights
            'bird-feeder': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Bird feeder
            'outdoor-rug': 'https://images.unsplash.com/photo-1586023492125-27b2c045efd7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Outdoor rug
            'garden-hose-reel': 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Garden hose
            'outdoor-umbrella': 'https://images.unsplash.com/photo-1513506003901-1e6a229e2d15?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Patio umbrella
            'outdoor-string-lights': 'https://images.unsplash.com/photo-1544957992-20349e4a8d0a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # String lights
            'garden-statue': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Garden statue
            'outdoor-cushions': 'https://images.unsplash.com/photo-1496747611176-843222e1e57c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Outdoor cushions
            'fire-pit': 'https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Fire pit
            'garden-planters': 'https://images.unsplash.com/photo-1539008835657-9e8e9680c956?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Garden planters
            'patio-furniture-set': 'https://images.unsplash.com/photo-1595777457583-95e059d581b8?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Patio furniture

            # Kitchen Items - All different kitchen appliances/tools
            'dish-drying-rack': 'https://images.unsplash.com/photo-1475178626620-a4d074967452?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Dish rack
            'wine-rack': 'https://images.unsplash.com/photo-1473966968600-fa801b869a1a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Wine rack
            'bread-box': 'https://images.unsplash.com/photo-1596755094514-f87e34085b2c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Bread box
            'utensil-holder': 'https://images.unsplash.com/photo-1598300042247-d088f8ab3a91?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Utensil holder
            'kitchen-scale': 'https://images.unsplash.com/photo-1621976360623-004223992275?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kitchen scale
            'fruit-bowl': 'https://images.unsplash.com/photo-1618354691373-d851c5c3a990?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Fruit bowl
            'coffee-mug-set': 'https://images.unsplash.com/photo-1586790170083-2f9ceadc732d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Coffee mugs
            'kitchen-canisters': 'https://images.unsplash.com/photo-1617137984095-74e4e5e3613f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Kitchen canisters
            'spice-rack': 'https://images.unsplash.com/photo-1593030761757-71fae45fa0e7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Spice rack
            'cutting-board-set': 'https://images.unsplash.com/photo-1594938298603-c8148c4dae35?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Cutting boards
            'stainless-steel-cookware': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Cookware
            'ceramic-dinnerware-set': 'https://images.unsplash.com/photo-1566492031773-4f4e44671d66?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Dinnerware

            # Lighting - All different lighting fixtures
            'smart-light-bulbs': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Smart bulbs
            'wall-sconces': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Wall sconces
            'ceiling-fan-with-light': 'https://images.unsplash.com/photo-1543512214-318c7553f230?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Ceiling fan
            'bedside-lamp-set': 'https://images.unsplash.com/photo-1592750475338-74b7b21085ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Bedside lamps
            'track-lighting-system': 'https://images.unsplash.com/photo-1580910051074-3eb694886505?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Track lighting
            'string-lights': 'https://images.unsplash.com/photo-1601784551446-20c9e07cdbdb?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # String lights
            'desk-lamp': 'https://images.unsplash.com/photo-1612198188060-c7c2a3b66eae?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Desk lamp
            'led-strip-lights': 'https://images.unsplash.com/photo-1590658268037-6bf12165a8df?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # LED strips
            'pendant-light': 'https://images.unsplash.com/photo-1484704849700-f032a568e944?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Pendant light
            'table-lamp-set': 'https://images.unsplash.com/photo-1558756520-22cfe5d382ca?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Table lamps
            'modern-floor-lamp': 'https://images.unsplash.com/photo-1572569511254-d8f925fe2cbb?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Floor lamp
            'crystal-chandelier': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',  # Chandelier
        }

        # Combine all relevant images
        all_relevant_images = {**kids_relevant_images, **home_relevant_images}

        # Update products with relevant images
        updated_count = 0

        # Process kids products first
        kids_products = Product.objects.filter(category__name__icontains='kid')
        for product in kids_products:
            if product.slug in all_relevant_images:
                try:
                    # Clear existing image first
                    if product.image:
                        product.image.delete(save=False)

                    image_url = all_relevant_images[product.slug]
                    response = requests.get(image_url, timeout=15)
                    if response.status_code == 200:
                        filename = f"relevant_{product.slug}.jpg"
                        product.image.save(
                            filename,
                            ContentFile(response.content),
                            save=True
                        )
                        updated_count += 1
                        self.stdout.write(f'Updated kids product with relevant image: {product.name}')
                    else:
                        self.stdout.write(f'Failed to download image for: {product.name}')

                except Exception as e:
                    self.stdout.write(f'Error updating {product.name}: {str(e)}')
            else:
                self.stdout.write(f'No specific image mapping for kids product: {product.slug}')

        # Process home decoration products
        home_products = Product.objects.filter(category__name__icontains='home')
        for product in home_products:
            if product.slug in all_relevant_images:
                try:
                    # Clear existing image first
                    if product.image:
                        product.image.delete(save=False)

                    image_url = all_relevant_images[product.slug]
                    response = requests.get(image_url, timeout=15)
                    if response.status_code == 200:
                        filename = f"relevant_{product.slug}.jpg"
                        product.image.save(
                            filename,
                            ContentFile(response.content),
                            save=True
                        )
                        updated_count += 1
                        self.stdout.write(f'Updated home product with relevant image: {product.name}')
                    else:
                        self.stdout.write(f'Failed to download image for: {product.name}')

                except Exception as e:
                    self.stdout.write(f'Error updating {product.name}: {str(e)}')
            else:
                self.stdout.write(f'No specific image mapping for home product: {product.slug}')

        self.stdout.write(self.style.SUCCESS(f'Successfully updated {updated_count} products with relevant category images!'))
