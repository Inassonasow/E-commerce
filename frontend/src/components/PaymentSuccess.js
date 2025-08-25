import React from 'react';
import { Link } from 'react-router-dom';
import './PaymentSuccess.css';

const PaymentSuccess = ({ paymentDetails }) => {
  const {
    transactionId = 'TXN_' + Date.now(),
    method = 'Orange Money',
    amount = 0,
    currency = 'FCFA'
  } = paymentDetails || {};

  return (
    <div className="payment-success-container">
      <div className="success-card">
        {/* Animation de succès */}
        <div className="success-animation">
          <div className="checkmark">
            <div className="check-icon">✓</div>
          </div>
        </div>

        {/* En-tête de succès */}
        <div className="success-header">
          <h1>🎉 Paiement réussi !</h1>
          <p>Votre commande a été confirmée et sera traitée rapidement</p>
        </div>

        {/* Détails de la transaction */}
        <div className="transaction-details">
          <h2>📋 Détails de votre transaction</h2>
          
          <div className="detail-grid">
            <div className="detail-item">
              <span className="detail-label">Numéro de transaction :</span>
              <span className="detail-value">{transactionId}</span>
            </div>
            
            <div className="detail-item">
              <span className="detail-label">Méthode de paiement :</span>
              <span className="detail-value">{method}</span>
            </div>
            
            <div className="detail-item">
              <span className="detail-label">Montant payé :</span>
              <span className="detail-value amount">{amount.toLocaleString()} {currency}</span>
            </div>
            
            <div className="detail-item">
              <span className="detail-label">Date et heure :</span>
              <span className="detail-value">{new Date().toLocaleString('fr-FR')}</span>
            </div>
          </div>
        </div>

        {/* Prochaines étapes */}
        <div className="next-steps">
          <h3>🚀 Prochaines étapes</h3>
          
          <div className="steps-timeline">
            <div className="step">
              <div className="step-icon">📧</div>
              <div className="step-content">
                <h4>Email de confirmation</h4>
                <p>Vous recevrez un email de confirmation dans les prochaines minutes</p>
              </div>
            </div>
            
            <div className="step">
              <div className="step-icon">📱</div>
              <div className="step-content">
                <h4>Notification SMS</h4>
                <p>Un SMS de confirmation vous sera envoyé</p>
              </div>
            </div>
            
            <div className="step">
              <div className="step-icon">🚚</div>
              <div className="step-content">
                <h4>Préparation de la commande</h4>
                <p>Votre commande sera préparée et expédiée sous 24-48h</p>
              </div>
            </div>
            
            <div className="step">
              <div className="step-icon">📦</div>
              <div className="step-content">
                <h4>Livraison</h4>
                <p>Vous recevrez un numéro de suivi pour suivre votre colis</p>
              </div>
            </div>
          </div>
        </div>

        {/* Actions */}
        <div className="success-actions">
          <Link to="/" className="btn btn-primary">
            🏠 Retour à l'accueil
          </Link>
          
          <Link to="/profile" className="btn btn-secondary">
            👤 Voir mes commandes
          </Link>
        </div>

        {/* Informations supplémentaires */}
        <div className="additional-info">
          <div className="info-card">
            <h4>📞 Besoin d'aide ?</h4>
            <p>Notre équipe support est disponible 24/7</p>
            <div className="contact-info">
              <span>📧 support@ecommerce.com</span>
              <span>📱 +221 77 123 45 67</span>
            </div>
          </div>
          
          <div className="info-card">
            <h4>💡 Conseils</h4>
            <ul>
              <li>Conservez votre numéro de transaction</li>
              <li>Vérifiez votre email pour les mises à jour</li>
              <li>Suivez votre commande dans votre profil</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PaymentSuccess;

