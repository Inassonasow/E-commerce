import React, { useState } from 'react';
import { useCart } from '../context/CartContext';
import { useAuth } from '../context/AuthContext';
import PaymentMethodLogo from './PaymentLogos';
import './PaymentForm.css';

const PaymentForm = ({ onPaymentSuccess, onPaymentError }) => {
  const { cartItems, getCartTotal, clearCart } = useCart();
  const { user } = useAuth();
  
  const [paymentMethod, setPaymentMethod] = useState('orange_money');
  const [isProcessing, setIsProcessing] = useState(false);
  const [paymentDetails, setPaymentDetails] = useState({
    phone: '',
    email: '',
    deliveryAddress: '',
    city: '',
    postalCode: '',
    country: 'Sénégal'
  });

  const [errors, setErrors] = useState({});

  // Méthodes de paiement disponibles
  const paymentMethods = [
    {
      id: 'orange_money',
      name: 'Orange Money',
      description: 'Paiement sécurisé via Orange Money',
      countries: ['Sénégal', 'Mali', 'Côte d\'Ivoire']
    },
    {
      id: 'wave',
      name: 'Wave',
      description: 'Paiement mobile rapide et sécurisé',
      countries: ['Sénégal']
    },
    {
      id: 'moov_money',
      name: 'Moov Money',
      description: 'Paiement mobile Moov',
      countries: ['Togo', 'Bénin', 'Niger']
    },
    {
      id: 'card',
      name: 'Carte bancaire',
      description: 'Visa, Mastercard, American Express',
      countries: ['Tous les pays']
    },
    {
      id: 'cash_on_delivery',
      name: 'Paiement à la livraison',
      description: 'Payez en espèces à la réception',
      countries: ['Tous les pays']
    }
  ];

  // Validation du formulaire
  const validateForm = () => {
    const newErrors = {};

    if (!paymentDetails.phone.trim()) {
      newErrors.phone = 'Le numéro de téléphone est requis';
    }

    if (!paymentDetails.email.trim()) {
      newErrors.email = 'L\'email est requis';
    }

    if (!paymentDetails.deliveryAddress.trim()) {
      newErrors.deliveryAddress = 'L\'adresse de livraison est requise';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  // Traitement du paiement
  const handlePayment = async (e) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    setIsProcessing(true);

    try {
      // Simuler le processus de paiement
      const paymentData = {
        method: paymentMethod,
        amount: getCartTotal(),
        currency: 'FCFA',
        items: cartItems,
        customer: {
          id: user?.id,
          email: paymentDetails.email,
          phone: paymentDetails.phone
        }
      };

      console.log('💳 Traitement du paiement:', paymentData);

      // Simulation d'un délai de traitement
      await new Promise(resolve => setTimeout(resolve, 3000));

      // Simuler un succès de paiement
      const paymentResult = {
        success: true,
        transactionId: 'TXN_' + Date.now(),
        method: paymentMethod,
        amount: getCartTotal(),
        currency: 'FCFA'
      };

      console.log('✅ Paiement réussi:', paymentResult);

      // Vider le panier après paiement réussi
      clearCart();
      
      // Appeler le callback de succès
      if (onPaymentSuccess) {
        onPaymentSuccess(paymentResult);
      }

    } catch (error) {
      console.error('❌ Erreur de paiement:', error);
      
      if (onPaymentError) {
        onPaymentError('Erreur lors du traitement du paiement. Veuillez réessayer.');
      }
    } finally {
      setIsProcessing(false);
    }
  };

  const totalWithShipping = getCartTotal() + 2000; // Frais de livraison fixes

  return (
    <div className="payment-form-container">
      <div className="payment-header">
        <h2>💳 Finaliser votre commande</h2>
        <p>Choisissez votre méthode de paiement préférée</p>
      </div>

      <div className="payment-content">
        {/* Résumé de la commande */}
        <div className="order-summary">
          <h3>📋 Résumé de votre commande</h3>
          <div className="order-items">
            {cartItems.map((item, index) => (
              <div key={index} className="order-item">
                <span className="item-name">{item.name}</span>
                <span className="item-quantity">x{item.quantity}</span>
                <span className="item-price">{(item.price * item.quantity).toLocaleString()} FCFA</span>
              </div>
            ))}
          </div>
          
          <div className="order-totals">
            <div className="total-line">
              <span>Sous-total:</span>
              <span>{getCartTotal().toLocaleString()} FCFA</span>
            </div>
            <div className="total-line">
              <span>Frais de livraison:</span>
              <span>2 000 FCFA</span>
            </div>
            <div className="total-line total-final">
              <span>Total à payer:</span>
              <span>{totalWithShipping.toLocaleString()} FCFA</span>
            </div>
          </div>
        </div>

        {/* Formulaire de paiement */}
        <form onSubmit={handlePayment} className="payment-form">
          {/* Méthodes de paiement */}
          <div className="payment-methods">
            <h3>💳 Choisissez votre méthode de paiement</h3>
            <div className="methods-grid">
              {paymentMethods.map((method) => (
                <div
                  key={method.id}
                  className={`method-option ${paymentMethod === method.id ? 'selected' : ''}`}
                  onClick={() => setPaymentMethod(method.id)}
                >
                  <div className="method-icon">
                    <PaymentMethodLogo method={method.id} size={48} />
                  </div>
                  <div className="method-info">
                    <h4>{method.name}</h4>
                    <p>{method.description}</p>
                  </div>
                  <div className="method-radio">
                    <input
                      type="radio"
                      name="paymentMethod"
                      value={method.id}
                      checked={paymentMethod === method.id}
                      onChange={() => setPaymentMethod(method.id)}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Informations de livraison */}
          <div className="delivery-section">
            <h3>🚚 Informations de livraison</h3>
            <div className="form-row">
              <div className="form-group">
                <label htmlFor="phone">📱 Téléphone *</label>
                <input
                  type="tel"
                  id="phone"
                  value={paymentDetails.phone}
                  onChange={(e) => setPaymentDetails({...paymentDetails, phone: e.target.value})}
                  className={errors.phone ? 'error' : ''}
                  placeholder="+221 77 123 45 67"
                />
                {errors.phone && <span className="field-error">{errors.phone}</span>}
              </div>
              
              <div className="form-group">
                <label htmlFor="email">📧 Email *</label>
                <input
                  type="email"
                  id="email"
                  value={paymentDetails.email}
                  onChange={(e) => setPaymentDetails({...paymentDetails, email: e.target.value})}
                  className={errors.email ? 'error' : ''}
                  placeholder="votre@email.com"
                />
                {errors.email && <span className="field-error">{errors.email}</span>}
              </div>
            </div>

            <div className="form-group full-width">
              <label htmlFor="deliveryAddress">🏠 Adresse de livraison *</label>
              <textarea
                id="deliveryAddress"
                value={paymentDetails.deliveryAddress}
                onChange={(e) => setPaymentDetails({...paymentDetails, deliveryAddress: e.target.value})}
                className={errors.deliveryAddress ? 'error' : ''}
                placeholder="Votre adresse complète de livraison"
                rows="3"
              />
              {errors.deliveryAddress && <span className="field-error">{errors.deliveryAddress}</span>}
            </div>
          </div>

          {/* Bouton de paiement */}
          <div className="payment-actions">
            <button
              type="submit"
              className="pay-button"
              disabled={isProcessing || cartItems.length === 0}
            >
              {isProcessing ? (
                <>
                  <span className="loading-spinner"></span>
                  Traitement en cours...
                </>
              ) : (
                <>
                  💳 Payer {totalWithShipping.toLocaleString()} FCFA
                </>
              )}
            </button>
            
            <p className="payment-security">
              🔒 Vos informations de paiement sont sécurisées et cryptées
            </p>
          </div>
        </form>
      </div>
    </div>
  );
};

export default PaymentForm;
