#!/usr/bin/env python3
"""
Script pour créer des tokens d'authentification pour les utilisateurs existants
"""

import os
import sys
import django

# Ajouter le répertoire du projet au chemin Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configurer Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from rest_framework.authtoken.models import Token
from user_auth.models import User

def create_tokens_for_users():
    """Créer des tokens pour tous les utilisateurs"""
    
    users = User.objects.all()
    print(f"🔍 Trouvé {users.count()} utilisateur(s)")
    
    for user in users:
        try:
            # Vérifier si l'utilisateur a déjà un token
            if Token.objects.filter(user=user).exists():
                token = Token.objects.get(user=user)
                print(f"✅ {user.email} a déjà un token: {token.key[:20]}...")
            else:
                # Créer un nouveau token
                token = Token.objects.create(user=user)
                print(f"🆕 Token créé pour {user.email}: {token.key[:20]}...")
                
        except Exception as e:
            print(f"❌ Erreur pour {user.email}: {e}")
    
    print(f"\n🎯 Total des tokens: {Token.objects.count()}")

if __name__ == "__main__":
    print("🚀 Création des tokens d'authentification...")
    print("=" * 50)
    
    create_tokens_for_users()
    
    print("\n" + "=" * 50)
    print("✅ Création des tokens terminée!")




