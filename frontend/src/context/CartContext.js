import React, { createContext, useContext, useState, useEffect } from 'react';
import axios from 'axios';

// Création du contexte du panier
const CartContext = createContext();

// Hook personnalisé pour utiliser le contexte
export const useCart = () => {
  const context = useContext(CartContext);
  if (!context) {
    throw new Error('useCart doit être utilisé dans un CartProvider');
  }
  return context;
};

export const CartProvider = ({ children }) => {
  const [cartItems, setCartItems] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Charger le panier depuis le localStorage au démarrage
  useEffect(() => {
    const savedCart = localStorage.getItem('cart');
    if (savedCart) {
      try {
        setCartItems(JSON.parse(savedCart));
      } catch (error) {
        console.error('Erreur lors du chargement du panier:', error);
        localStorage.removeItem('cart');
      }
    }
  }, []);

  // Sauvegarder le panier dans le localStorage à chaque modification
  useEffect(() => {
    localStorage.setItem('cart', JSON.stringify(cartItems));
  }, [cartItems]);

  // Ajouter un produit au panier
  const addToCart = async (product, quantity = 1) => {
    try {
      setError(null);
      setLoading(true);

      // Vérifier si le produit est déjà dans le panier
      const existingItemIndex = cartItems.findIndex(item => item.id === product.id);
      
      if (existingItemIndex >= 0) {
        // Mettre à jour la quantité
        const updatedItems = [...cartItems];
        updatedItems[existingItemIndex].quantity += quantity;
        setCartItems(updatedItems);
      } else {
        // Ajouter un nouveau produit
        const newItem = {
          ...product,
          quantity: quantity,
          addedAt: new Date().toISOString()
        };
        setCartItems(prev => [...prev, newItem]);
      }

      // Appel API pour sauvegarder sur le serveur (si connecté) - TEMPORAIREMENT DÉSACTIVÉ
      // const token = localStorage.getItem('authToken');
      // if (token) {
      //   try {
      //     await axios.post('/cart/add/', {
      //       product_id: product.id,
      //       quantity: quantity
      //     });
      //   } catch (apiError) {
      //     console.error('Erreur lors de la sauvegarde sur le serveur:', apiError);
      //     // Ne pas bloquer l'ajout local en cas d'erreur serveur
      //   }
      // }

      return { success: true };
    } catch (error) {
      console.error('Erreur lors de l\'ajout au panier:', error);
      setError('Erreur lors de l\'ajout au panier');
      return { success: false, error: 'Erreur lors de l\'ajout au panier' };
    } finally {
      setLoading(false);
    }
  };

  // Supprimer un produit du panier
  const removeFromCart = (productId) => {
    setCartItems(prev => prev.filter(item => item.id !== productId));
    
    // Appel API pour supprimer du serveur (si connecté)
    const token = localStorage.getItem('authToken');
    if (token) {
      axios.delete(`/cart/remove/${productId}/`).catch(console.error);
    }
  };

  // Mettre à jour la quantité d'un produit
  const updateQuantity = (productId, newQuantity) => {
    if (newQuantity <= 0) {
      removeFromCart(productId);
      return;
    }

    setCartItems(prev => 
      prev.map(item => 
        item.id === productId 
          ? { ...item, quantity: newQuantity }
          : item
      )
    );

    // Appel API pour mettre à jour sur le serveur (si connecté)
    const token = localStorage.getItem('authToken');
    if (token) {
      axios.put(`/cart/update/${productId}/`, {
        quantity: newQuantity
      }).catch(console.error);
    }
  };

  // Vider le panier
  const clearCart = () => {
    setCartItems([]);
    localStorage.removeItem('cart');
    
    // Appel API pour vider le panier sur le serveur (si connecté)
    const token = localStorage.getItem('authToken');
    if (token) {
      axios.delete('/cart/clear/').catch(console.error);
    }
  };

  // Calculer le total du panier
  const getCartTotal = () => {
    return cartItems.reduce((total, item) => {
      const price = parseFloat(item.price) || 0;
      const quantity = parseInt(item.quantity) || 0;
      return total + (price * quantity);
    }, 0);
  };

  // Calculer le nombre total d'articles
  const getCartItemCount = () => {
    return cartItems.reduce((total, item) => total + (parseInt(item.quantity) || 0), 0);
  };

  // Vérifier si le panier est vide
  const isCartEmpty = () => {
    return cartItems.length === 0;
  };

  // Obtenir un produit spécifique du panier
  const getCartItem = (productId) => {
    return cartItems.find(item => item.id === productId);
  };

  const value = {
    cartItems,
    loading,
    error,
    addToCart,
    removeFromCart,
    updateQuantity,
    clearCart,
    getCartTotal,
    getCartItemCount,
    isCartEmpty,
    getCartItem
  };

  return (
    <CartContext.Provider value={value}>
      {children}
    </CartContext.Provider>
  );
};




