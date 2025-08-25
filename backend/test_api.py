#!/usr/bin/env python3
"""
Script de test pour vérifier l'API d'authentification
"""

import requests
import json

# Configuration
BASE_URL = "http://localhost:8000/api"
LOGIN_URL = f"{BASE_URL}/auth/login/"
REGISTER_URL = f"{BASE_URL}/auth/register/"

def test_login():
    """Test de connexion"""
    print("🔐 Test de connexion...")
    
    login_data = {
        "email": "test@example.com",
        "password": "test123"
    }
    
    try:
        response = requests.post(LOGIN_URL, json=login_data)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Connexion réussie! Token: {data.get('token', 'N/A')[:20]}...")
        else:
            print(f"❌ Échec de la connexion: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Impossible de se connecter au serveur. Vérifiez que Django est démarré.")
    except Exception as e:
        print(f"❌ Erreur: {e}")

def test_register():
    """Test d'inscription"""
    print("\n📝 Test d'inscription...")
    
    register_data = {
        "username": "testuser2",
        "email": "test2@example.com",
        "password": "SecurePass123!",
        "password_confirm": "SecurePass123!",
        "first_name": "Test",
        "last_name": "User"
    }
    
    try:
        response = requests.post(REGISTER_URL, json=register_data)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 201:
            data = response.json()
            print(f"✅ Inscription réussie! Token: {data.get('token', 'N/A')[:20]}...")
        else:
            print(f"❌ Échec de l'inscription: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Impossible de se connecter au serveur. Vérifiez que Django est démarré.")
    except Exception as e:
        print(f"❌ Erreur: {e}")

def test_server_status():
    """Test du statut du serveur"""
    print("🌐 Test du statut du serveur...")
    
    try:
        response = requests.get("http://localhost:8000/admin/")
        if response.status_code == 200:
            print("✅ Serveur Django fonctionne!")
        else:
            print(f"⚠️ Serveur répond mais avec le statut: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Serveur Django non accessible sur localhost:8000")
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    print("🚀 Test de l'API d'authentification Django")
    print("=" * 50)
    
    test_server_status()
    test_login()
    test_register()
    
    print("\n" + "=" * 50)
    print("✅ Tests terminés!")
