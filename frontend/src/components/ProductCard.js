import React from 'react';
import { useCart } from '../context/CartContext';
import { useAuth } from '../context/AuthContext';
import { useNotification } from '../context/NotificationContext';
import './ProductCard.css';

const ProductCard = ({ product }) => {
  const { addToCart } = useCart();
  const { isAuthenticated } = useAuth();
  const { showNotification } = useNotification();

  // Fonction pour extraire la valeur d'une propriété (peut être un objet ou une chaîne)
  const extractValue = (value, defaultValue = "") => {
    if (value === null || value === undefined) return defaultValue;
    if (typeof value === 'string') return value;
    if (typeof value === 'object' && value.name) return value.name;
    if (typeof value === 'object' && value.title) return value.title;
    if (typeof value === 'number') return value.toString();
    return defaultValue;
  };

  // Validation et valeurs par défaut pour le produit
  const safeProduct = {
    id: product?.id || 0,
    name: extractValue(product?.name, "Produit sans nom"),
    description: extractValue(product?.description, "Aucune description disponible"),
    price: typeof product?.price === 'string' ? parseFloat(product?.price) : (product?.price || 0),
    image: product?.image && product.image.startsWith('http') ? product.image : extractValue(product?.image, "📦"),
    category: product?.category && typeof product?.category === 'object' ? product.category.name : extractValue(product?.category, "Général")
  };

  console.log('ProductCard - Produit reçu:', product);
  console.log('ProductCard - Produit sécurisé:', safeProduct);

  // Vérifier si l'image est une URL ou un emoji
  const isImageUrl = safeProduct.image && safeProduct.image.startsWith('http');

  const handleAddToCart = () => {
    if (!isAuthenticated) {
      showNotification('Veuillez vous connecter pour ajouter des produits au panier', 'warning');
      return;
    }

    const result = addToCart({
      id: safeProduct.id,
      name: safeProduct.name,
      price: safeProduct.price,
      image: safeProduct.image,
      quantity: 1
    });

    if (result.success) {
      showNotification(`${safeProduct.name} ajouté au panier !`, 'success');
    } else {
      showNotification(result.message || 'Erreur lors de l\'ajout au panier', 'error');
    }
  };

  // Calculer le prix en FCFA avec une valeur par défaut
  const priceInFCFA = safeProduct.price || 0;

  return (
    <div className="product-card">
      <div className="product-image">
        {isImageUrl ? (
          <img src={safeProduct.image} alt={safeProduct.name} />
        ) : (
          <div className="product-emoji">{safeProduct.image}</div>
        )}
      </div>
      
      <div className="product-info">
        <h3 className="product-name">{safeProduct.name}</h3>
        <p className="product-description">{safeProduct.description}</p>
        <p className="product-category">{safeProduct.category}</p>
        
        <div className="product-price">
          <span className="price-amount">{priceInFCFA.toLocaleString()}</span>
          <span className="price-currency"> FCFA</span>
        </div>
      </div>
      
      <button 
        className="add-to-cart-button"
        onClick={handleAddToCart}
      >
        🛒 Ajouter au panier
      </button>
    </div>
  );
};

export default ProductCard;


