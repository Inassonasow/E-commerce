#!/usr/bin/env python
"""
Script pour créer des données de test pour l'E-commerce
"""

import os
import sys
import django
from decimal import Decimal

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from user_auth.models import User
from products.models import Category, Product, Review
from orders.models import Cart, CartItem

def create_test_data():
    print("🚀 Création des données de test...")
    
    # Créer un utilisateur de test
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'User'
        }
    )
    if created:
        user.set_password('test123')
        user.save()
        print("✅ Utilisateur de test créé")
    else:
        print("ℹ️ Utilisateur de test existe déjà")
    
    # Créer des catégories
    categories_data = [
        {
            'name': 'Électronique',
            'description': 'Smartphones, ordinateurs, accessoires tech'
        },
        {
            'name': 'Vêtements',
            'description': 'Mode homme, femme et enfants'
        },
        {
            'name': 'Livres',
            'description': 'Romans, essais, guides pratiques'
        },
        {
            'name': 'Sport',
            'description': 'Équipements et vêtements de sport'
        },
        {
            'name': 'Maison',
            'description': 'Décoration, mobilier, jardinage'
        }
    ]
    
    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults=cat_data
        )
        categories.append(category)
        if created:
            print(f"✅ Catégorie '{category.name}' créée")
    
    # Créer des produits
    products_data = [
        {
            'name': 'iPhone 15 Pro',
            'description': 'Le dernier iPhone avec caméra professionnelle et puce A17 Pro',
            'price': Decimal('1199.99'),
            'category': categories[0],  # Électronique
            'stock': 25,
            'image': 'https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=400'
        },
        {
            'name': 'MacBook Air M2',
            'description': 'Ordinateur portable ultra-léger avec puce M2',
            'price': Decimal('1299.99'),
            'category': categories[0],  # Électronique
            'stock': 15,
            'image': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=400'
        },
        {
            'name': 'T-shirt Premium',
            'description': 'T-shirt en coton bio de haute qualité',
            'price': Decimal('29.99'),
            'category': categories[1],  # Vêtements
            'stock': 100,
            'image': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400'
        },
        {
            'name': 'Jeans Classic',
            'description': 'Jeans confortable et durable',
            'price': Decimal('79.99'),
            'category': categories[1],  # Vêtements
            'stock': 50,
            'image': 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=400'
        },
        {
            'name': 'Le Petit Prince',
            'description': 'Édition collector du classique de Saint-Exupéry',
            'price': Decimal('19.99'),
            'category': categories[2],  # Livres
            'stock': 200,
            'image': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400'
        },
        {
            'name': 'Ballon de Football',
            'description': 'Ballon officiel taille 5 pour matchs',
            'price': Decimal('45.99'),
            'category': categories[3],  # Sport
            'stock': 30,
            'image': 'https://images.unsplash.com/photo-1552318965-6e6be7484ada?w=400'
        },
        {
            'name': 'Vase Décoratif',
            'description': 'Vase en céramique pour décoration intérieure',
            'price': Decimal('89.99'),
            'category': categories[4],  # Maison
            'stock': 20,
            'image': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400'
        },
        {
            'name': 'Casque Bluetooth',
            'description': 'Casque sans fil avec réduction de bruit',
            'price': Decimal('199.99'),
            'category': categories[0],  # Électronique
            'stock': 40,
            'image': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400'
        }
    ]
    
    products = []
    for prod_data in products_data:
        product, created = Product.objects.get_or_create(
            name=prod_data['name'],
            defaults=prod_data
        )
        products.append(product)
        if created:
            print(f"✅ Produit '{product.name}' créé")
    
    # Créer quelques avis
    reviews_data = [
        {
            'product': products[0],  # iPhone
            'user': user,
            'rating': 5,
            'comment': 'Excellent produit, très satisfait de mon achat !'
        },
        {
            'product': products[1],  # MacBook
            'user': user,
            'rating': 4,
            'comment': 'Très bon ordinateur, un peu cher mais ça vaut le coup.'
        },
        {
            'product': products[2],  # T-shirt
            'user': user,
            'rating': 5,
            'comment': 'Qualité exceptionnelle, je recommande !'
        }
    ]
    
    for review_data in reviews_data:
        review, created = Review.objects.get_or_create(
            product=review_data['product'],
            user=review_data['user'],
            defaults=review_data
        )
        if created:
            print(f"✅ Avis créé pour '{review.product.name}'")
    
    # Créer un panier de test
    cart, created = Cart.objects.get_or_create(user=user)
    if created:
        print("✅ Panier de test créé")
    
    # Ajouter quelques produits au panier
    cart_items_data = [
        {'product': products[0], 'quantity': 1},  # iPhone
        {'product': products[2], 'quantity': 2},  # 2 T-shirts
    ]
    
    for item_data in cart_items_data:
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=item_data['product'],
            defaults={'quantity': item_data['quantity']}
        )
        if created:
            print(f"✅ Article ajouté au panier: {item_data['product'].name}")
    
    print("\n🎉 Données de test créées avec succès !")
    print(f"📊 Résumé:")
    print(f"   - {Category.objects.count()} catégories")
    print(f"   - {Product.objects.count()} produits")
    print(f"   - {Review.objects.count()} avis")
    print(f"   - {Cart.objects.count()} panier")
    print(f"   - {CartItem.objects.count()} articles dans le panier")
    print(f"\n🔑 Compte de test: testuser / test123")
    print(f"🔑 Admin: admin / admin123")

if __name__ == '__main__':
    create_test_data()
