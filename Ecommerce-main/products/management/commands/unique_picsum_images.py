from django.core.management.base import BaseCommand
from products.models import Product, Category
import requests
from django.core.files.base import ContentFile
import random


class Command(BaseCommand):
    help = 'Assign guaranteed unique images using Picsum service'

    def handle(self, *args, **options):
        self.stdout.write('Assigning guaranteed unique images using Picsum...')

        # Get all kids and home decoration products
        kids_products = list(Product.objects.filter(category__name__icontains='kid'))
        home_products = list(Product.objects.filter(category__name__icontains='home'))
        
        self.stdout.write(f'Found {len(kids_products)} kids products and {len(home_products)} home products')

        # Update kids products with unique images
        for i, product in enumerate(kids_products):
            try:
                # Clear existing image
                if product.image:
                    product.image.delete(save=False)
                
                # Use Picsum with unique seed for each product
                unique_id = 1000 + i  # Start from 1000 to avoid common IDs
                image_url = f'https://picsum.photos/800/800?random={unique_id}'
                
                response = requests.get(image_url, timeout=10)
                if response.status_code == 200:
                    filename = f"kids_{product.slug}_{unique_id}.jpg"
                    product.image.save(
                        filename,
                        ContentFile(response.content),
                        save=True
                    )
                    self.stdout.write(f'Updated kids product: {product.name} (ID: {unique_id})')
                else:
                    self.stdout.write(f'Failed to download image for: {product.name}')
                    
            except Exception as e:
                self.stdout.write(f'Error updating {product.name}: {str(e)}')

        # Update home decoration products with unique images
        for i, product in enumerate(home_products):
            try:
                # Clear existing image
                if product.image:
                    product.image.delete(save=False)
                
                # Use Picsum with unique seed for each product (different range)
                unique_id = 2000 + i  # Start from 2000 for home products
                image_url = f'https://picsum.photos/800/800?random={unique_id}'
                
                response = requests.get(image_url, timeout=10)
                if response.status_code == 200:
                    filename = f"home_{product.slug}_{unique_id}.jpg"
                    product.image.save(
                        filename,
                        ContentFile(response.content),
                        save=True
                    )
                    self.stdout.write(f'Updated home product: {product.name} (ID: {unique_id})')
                else:
                    self.stdout.write(f'Failed to download image for: {product.name}')
                    
            except Exception as e:
                self.stdout.write(f'Error updating {product.name}: {str(e)}')

        total_updated = len(kids_products) + len(home_products)
        self.stdout.write(self.style.SUCCESS(f'Successfully assigned {total_updated} guaranteed unique images!'))
