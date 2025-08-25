import React, { useState } from 'react';
import { useCart } from '../context/CartContext';
import { useAuth } from '../context/AuthContext';
import CartItem from './CartItem';
import PaymentForm from './PaymentForm';
import PaymentSuccess from './PaymentSuccess';
import './Cart.css';

const Cart = () => {
  const { cartItems, getCartTotal, clearCart } = useCart();
  const { user } = useAuth();
  const [showPayment, setShowPayment] = useState(false);
  const [paymentSuccess, setPaymentSuccess] = useState(null);

  // Conversion du prix total en FCFA (1 EUR = 655.957 FCFA)
  const totalPriceInFCFA = Math.round(getCartTotal() * 655.957);

  const handleCheckout = () => {
    if (!user) {
      // Rediriger vers la connexion si pas connecté
      window.location.href = '/login';
      return;
    }
    setShowPayment(true);
  };

  const handlePaymentSuccess = (paymentResult) => {
    setPaymentSuccess(paymentResult);
    setShowPayment(false);
  };

  const handlePaymentError = (error) => {
    alert(error);
  };

  const handleBackToCart = () => {
    setShowPayment(false);
    setPaymentSuccess(null);
  };

  // Si le paiement est en cours
  if (showPayment) {
    return (
      <div className="cart-page">
        <div className="cart-header">
          <button onClick={handleBackToCart} className="back-btn">
            ← Retour au panier
          </button>
          <h1 className="page-title">💳 Finaliser votre commande</h1>
        </div>
        <PaymentForm 
          onPaymentSuccess={handlePaymentSuccess}
          onPaymentError={handlePaymentError}
        />
      </div>
    );
  }

  // Si le paiement a réussi
  if (paymentSuccess) {
    return (
      <div className="cart-page">
        <PaymentSuccess paymentDetails={paymentSuccess} />
      </div>
    );
  }

  // Panier vide
  if (cartItems.length === 0) {
    return (
      <div className="cart-page">
        <h1 className="page-title">Votre Panier</h1>
        <div className="empty-cart">
          <div className="empty-cart-icon">🛒</div>
          <h2>Votre panier est vide</h2>
              <p>Ajoutez des produits pour commencer vos achats !</p>
        </div>
      </div>
    );
  }

  return (
    <div className="cart-page">
      <h1 className="page-title">Votre Panier</h1>
      
      <div className="cart-content">
        <div className="cart-items">
          {cartItems.map(item => (
            <CartItem key={item.id} item={item} />
          ))}
        </div>
        
        <div className="cart-summary card">
          <h3>Résumé de la commande</h3>
          <div className="summary-row">
            <span>Total ({cartItems.length} article{cartItems.length > 1 ? 's' : ''})</span>
            <span className="total-price">{totalPriceInFCFA.toLocaleString()} FCFA</span>
          </div>
          
          <div className="cart-actions">
            <button 
              className="btn btn-success checkout-btn"
              onClick={handleCheckout}
            >
              🚀 Passer la commande
            </button>
            <button 
              className="btn btn-danger clear-cart-btn"
              onClick={clearCart}
            >
              🗑️ Vider le panier
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Cart;


