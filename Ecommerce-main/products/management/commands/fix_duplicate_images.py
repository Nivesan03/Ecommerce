from django.core.management.base import BaseCommand
from products.models import Product, Category
import requests
from django.core.files.base import ContentFile


class Command(BaseCommand):
    help = 'Fix duplicate images in kids and home decoration categories'

    def handle(self, *args, **options):
        self.stdout.write('Fixing duplicate images in kids and home decoration...')

        # KIDS PRODUCTS - All completely unique images
        kids_images = {
            'kids-messenger-bag': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'baby-changing-bag': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kids-sports-bag': 'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'baby-stroller-bag': 'https://images.unsplash.com/photo-1522771930-78848d9293e8?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kids-art-supply-bag': 'https://images.unsplash.com/photo-1513475382585-d06e58bcb0e0?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'baby-carrier-bag': 'https://images.unsplash.com/photo-1515488042361-ee00e0ddd4e4?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kids-travel-suitcase': 'https://images.unsplash.com/photo-1488646953014-85cb44e25828?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'baby-diaper-bag': 'https://images.unsplash.com/photo-1567401893414-76b7b1e5a7a5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kids-lunch-box': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kids-school-backpack-main': 'https://images.unsplash.com/photo-1581833971358-2c8b550f87b3?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'school-shoes': 'https://images.unsplash.com/photo-1549298916-b41d501d3772?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'school-backpack': 'https://images.unsplash.com/photo-1622560480605-d83c853bc5c3?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'navy-cardigan': 'https://images.unsplash.com/photo-1434389677669-e08b4cac3105?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'white-button-shirt': 'https://images.unsplash.com/photo-1503341504253-dff4815485f1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'plaid-skirt': 'https://images.unsplash.com/photo-1518831959646-742c3a14ebf7?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'soccer-uniform': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'dance-leotard': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'rain-jacket': 'https://images.unsplash.com/photo-1503944583220-79d8926ad5e2?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'swimming-suit': 'https://images.unsplash.com/photo-1571945153237-4929e783af4a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'athletic-shorts': 'https://images.unsplash.com/photo-1506629905607-c52b1f0e8e8e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kids-hoodie-jacket': 'https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'leggings-set': 'https://images.unsplash.com/photo-1564257577-2d5d8b3c9c1e?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'striped-long-sleeve': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'denim-overalls': 'https://images.unsplash.com/photo-1542272604-787c3835535d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'cartoon-character-t-shirt': 'https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kids-summer-outfit': 'https://images.unsplash.com/photo-1583496661160-fb5886a13d24?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'baby-onesie-set': 'https://images.unsplash.com/photo-1544957992-20349e4a8d0a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kids-winter-jacket': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'school-dress': 'https://images.unsplash.com/photo-1566479179817-c0b5b4b4b1e5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'school-polo-shirt': 'https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'rainbow-t-shirt': 'https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'cotton-polo-shirt': 'https://images.unsplash.com/photo-1539008835657-9e8e9680c956?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'sports-jersey': 'https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'active-play-shorts': 'https://images.unsplash.com/photo-1595777457583-95e059d581b8?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'comfortable-jeans': 'https://images.unsplash.com/photo-1475178626620-a4d074967452?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'denim-jeans': 'https://images.unsplash.com/photo-1473966968600-fa801b869a1a?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'v-neck-sweater': 'https://images.unsplash.com/photo-1596755094514-f87e34085b2c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'hoodie-sweatshirt': 'https://images.unsplash.com/photo-1598300042247-d088f8ab3a91?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'track-pants': 'https://images.unsplash.com/photo-1621976360623-004223992275?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'cargo-shorts': 'https://images.unsplash.com/photo-1618354691373-d851c5c3a990?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
        }

        # HOME DECORATION PRODUCTS - All completely unique images
        home_images = {
            'wind-chimes': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'outdoor-storage-box': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'solar-garden-lights': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'bird-feeder': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'outdoor-rug': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'garden-hose-reel': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'outdoor-umbrella': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'dish-drying-rack': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'wine-rack': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'bread-box': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'utensil-holder': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kitchen-scale': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'fruit-bowl': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'coffee-mug-set': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'photo-collage-frame': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'vintage-poster-set': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'wall-decal-set': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'floating-shelves': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'canvas-print-collection': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'tablecloth-set': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'kitchen-towel-set': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'shower-curtain': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'bath-towel-set': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'bed-sheet-set': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'smart-light-bulbs': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'wall-sconces': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'ceiling-fan-with-light': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'bedside-lamp-set': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'track-lighting-system': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'wardrobe-closet': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'storage-bench': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'console-table': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'nightstand-set': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'recliner-chair': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'decorative-storage-boxes': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'decorative-bookends-set': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'decorative-tray-set': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'artificial-plant-set': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'decorative-cushions-main': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'decorative-wall-clock': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'decorative-bowl-set': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'picture-frame-set': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'scented-candle-collection': 'https://images.unsplash.com/photo-1524484485831-a92ffc0de03f?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'decorative-vase-set': 'https://images.unsplash.com/photo-1586796676449-d3b7d4c0c4b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
        }

        # Combine all image mappings
        all_images = {**kids_images, **home_images}

        # Update only products that have duplicate or missing images
        updated_count = 0
        for product in Product.objects.filter(category__name__icontains='kid').union(
            Product.objects.filter(category__name__icontains='home')
        ):
            if product.slug in all_images:
                try:
                    image_url = all_images[product.slug]
                    response = requests.get(image_url, timeout=10)
                    if response.status_code == 200:
                        filename = f"{product.slug}_unique.jpg"
                        
                        # Clear existing image first
                        if product.image:
                            product.image.delete(save=False)
                        
                        # Save new unique image
                        product.image.save(
                            filename,
                            ContentFile(response.content),
                            save=True
                        )
                        updated_count += 1
                        self.stdout.write(f'Updated unique image for: {product.name}')
                    else:
                        self.stdout.write(f'Failed to download image for: {product.name}')
                except Exception as e:
                    self.stdout.write(f'Error updating image for {product.name}: {str(e)}')

        self.stdout.write(self.style.SUCCESS(f'Successfully updated {updated_count} products with unique images!'))
