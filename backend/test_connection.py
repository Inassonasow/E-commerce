import requests
import json

def test_api_connection():
    """Test simple de la connexion à l'API"""
    
    base_url = "http://localhost:8000"
    
    print("🧪 Test de connexion à l'API...")
    print(f"URL de base: {base_url}")
    
    # Test 1: Vérifier que le serveur répond
    try:
        response = requests.get(f"{base_url}/")
        print(f"✅ Serveur répond: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Impossible de se connecter au serveur")
        return False
    
    # Test 2: Tester l'endpoint des catégories
    try:
        response = requests.get(f"{base_url}/api/categories/")
        print(f"✅ API Catégories: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Données: {len(data.get('results', data))} catégories")
    except Exception as e:
        print(f"❌ Erreur API Catégories: {e}")
    
    # Test 3: Tester l'endpoint des produits
    try:
        response = requests.get(f"{base_url}/api/products/")
        print(f"✅ API Produits: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Données: {len(data.get('results', data))} produits")
    except Exception as e:
        print(f"❌ Erreur API Produits: {e}")
    
    # Test 4: Tester l'endpoint d'authentification
    try:
        response = requests.get(f"{base_url}/api/auth/login/")
        print(f"✅ API Auth: {response.status_code}")
    except Exception as e:
        print(f"❌ Erreur API Auth: {e}")
    
    return True

if __name__ == "__main__":
    test_api_connection()
