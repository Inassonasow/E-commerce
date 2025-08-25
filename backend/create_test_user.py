#!/usr/bin/env python3
"""
Script pour créer un utilisateur de test dans Django
"""

import os
import sys
import django

# Ajouter le répertoire du projet au chemin Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configurer Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from user_auth.models import User
from django.contrib.auth.hashers import make_password

def create_test_user():
    """Créer un utilisateur de test"""
    
    # Vérifier si l'utilisateur existe déjà
    if User.objects.filter(email='test@example.com').exists():
        print("✅ L'utilisateur test@example.com existe déjà!")
        return
    
    # Créer l'utilisateur de test
    try:
        user = User.objects.create(
            username='testuser',
            email='test@example.com',
            password=make_password('test123'),
            first_name='Test',
            last_name='User',
            is_active=True
        )
        
        print(f"✅ Utilisateur de test créé avec succès!")
        print(f"   Username: {user.username}")
        print(f"   Email: {user.email}")
        print(f"   Mot de passe: test123")
        
    except Exception as e:
        print(f"❌ Erreur lors de la création de l'utilisateur: {e}")

def create_admin_user():
    """Créer un utilisateur admin"""
    
    # Vérifier si l'admin existe déjà
    if User.objects.filter(email='admin@example.com').exists():
        print("✅ L'admin admin@example.com existe déjà!")
        return
    
    # Créer l'admin
    try:
        admin = User.objects.create(
            username='admin',
            email='admin@example.com',
            password=make_password('admin123'),
            first_name='Admin',
            last_name='User',
            is_active=True,
            is_staff=True,
            is_superuser=True
        )
        
        print(f"✅ Admin créé avec succès!")
        print(f"   Username: {admin.username}")
        print(f"   Email: {admin.email}")
        print(f"   Mot de passe: admin123")
        
    except Exception as e:
        print(f"❌ Erreur lors de la création de l'admin: {e}")

if __name__ == "__main__":
    print("🚀 Création des utilisateurs de test...")
    print("=" * 50)
    
    create_test_user()
    create_admin_user()
    
    print("\n" + "=" * 50)
    print("✅ Création terminée!")
    print("\n🔑 Comptes de test disponibles:")
    print("   Utilisateur: test@example.com / test123")
    print("   Admin: admin@example.com / admin123")




