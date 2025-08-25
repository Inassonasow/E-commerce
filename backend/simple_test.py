#!/usr/bin/env python3
"""
Script de test simple pour l'API d'authentification
"""

import urllib.request
import urllib.parse
import json

# Configuration
BASE_URL = "http://localhost:8000/api"
LOGIN_URL = f"{BASE_URL}/auth/login/"

def test_login():
    """Test de connexion simple"""
    print("🔐 Test de connexion...")
    
    login_data = {
        "email": "test@example.com",
        "password": "test123"
    }
    
    # Convertir les données en JSON
    data = json.dumps(login_data).encode('utf-8')
    
    try:
        # Créer la requête
        req = urllib.request.Request(
            LOGIN_URL,
            data=data,
            headers={'Content-Type': 'application/json'}
        )
        
        # Envoyer la requête
        with urllib.request.urlopen(req) as response:
            response_data = response.read().decode('utf-8')
            print(f"✅ Connexion réussie!")
            print(f"Status: {response.status}")
            print(f"Response: {response_data}")
            
    except urllib.error.HTTPError as e:
        print(f"❌ Erreur HTTP: {e.code}")
        print(f"Response: {e.read().decode('utf-8')}")
    except urllib.error.URLError as e:
        print(f"❌ Erreur de connexion: {e.reason}")
    except Exception as e:
        print(f"❌ Erreur: {e}")

def test_server_status():
    """Test du statut du serveur"""
    print("🌐 Test du statut du serveur...")
    
    try:
        response = urllib.request.urlopen("http://localhost:8000/admin/")
        if response.status == 200:
            print("✅ Serveur Django fonctionne!")
        else:
            print(f"⚠️ Serveur répond mais avec le statut: {response.status}")
    except urllib.error.URLError as e:
        print(f"❌ Serveur Django non accessible sur localhost:8000")
    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == "__main__":
    print("🚀 Test simple de l'API d'authentification Django")
    print("=" * 50)
    
    test_server_status()
    test_login()
    
    print("\n" + "=" * 50)
    print("✅ Tests terminés!")




