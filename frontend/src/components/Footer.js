import React from 'react';
import './Footer.css';

const Footer = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="footer">
      <div className="footer-content">
        {/* Section principale */}
        <div className="footer-main">
          <div className="footer-section">
            <h3 className="footer-title">🛍️ E-Commerce Pro</h3>
            <p className="footer-description">
              Votre boutique en ligne de confiance pour tous vos besoins. 
              Qualité, prix compétitifs et service client exceptionnel.
            </p>
            <div className="social-links">
              <a href="#" className="social-link" aria-label="Facebook">
                📘 Facebook
              </a>
              <a href="#" className="social-link" aria-label="Instagram">
                📷 Instagram
              </a>
              <a href="#" className="social-link" aria-label="Twitter">
                🐦 Twitter
              </a>
              <a href="#" className="social-link" aria-label="LinkedIn">
                💼 LinkedIn
              </a>
            </div>
          </div>

          <div className="footer-section">
            <h4 className="footer-subtitle">🏪 Nos Services</h4>
            <ul className="footer-links">
              <li><a href="#" className="footer-link">Livraison rapide</a></li>
              <li><a href="#" className="footer-link">Retours gratuits</a></li>
              <li><a href="#" className="footer-link">Support 24/7</a></li>
              <li><a href="#" className="footer-link">Garantie produit</a></li>
              <li><a href="#" className="footer-link">Paiement sécurisé</a></li>
            </ul>
          </div>

          <div className="footer-section">
            <h4 className="footer-subtitle">📋 Informations</h4>
            <ul className="footer-links">
              <li><a href="#" className="footer-link">À propos de nous</a></li>
              <li><a href="#" className="footer-link">Conditions d'utilisation</a></li>
              <li><a href="#" className="footer-link">Politique de confidentialité</a></li>
              <li><a href="#" className="footer-link">FAQ</a></li>
              <li><a href="#" className="footer-link">Contact</a></li>
            </ul>
          </div>

          <div className="footer-section">
            <h4 className="footer-subtitle">💳 Moyens de Paiement</h4>
            <div className="payment-methods">
              <div className="payment-method">💳 Carte</div>
              <div className="payment-method">🟠 Orange Money</div>
              <div className="payment-method">🟣 Wave</div>
              <div className="payment-method">🔵 Moov Money</div>
              <div className="payment-method">💵 Espèces</div>
            </div>
            <div className="newsletter">
              <h5>📧 Newsletter</h5>
              <p>Restez informé de nos offres !</p>
              <div className="newsletter-input">
                <input type="email" placeholder="Votre email" />
                <button type="button">S'abonner</button>
              </div>
            </div>
          </div>
        </div>

        {/* Section de contact */}
        <div className="footer-contact">
          <div className="contact-info">
            <div className="contact-item">
              <span className="contact-icon">📍</span>
              <span>123 Rue du Commerce, Abidjan, Côte d'Ivoire</span>
            </div>
            <div className="contact-item">
              <span className="contact-icon">📞</span>
              <span>+225 27 22 49 89 12</span>
            </div>
            <div className="contact-item">
              <span className="contact-icon">✉️</span>
              <span>contact@ecommerce-pro.ci</span>
            </div>
          </div>
        </div>

        {/* Ligne de séparation */}
        <div className="footer-divider"></div>

        {/* Section copyright et signature */}
        <div className="footer-bottom">
          <div className="copyright">
            <p>&copy; {currentYear} E-Commerce Pro. Tous droits réservés.</p>
          </div>
          <div className="developer-signature">
            <p>
              🚀 Développé avec ❤️ par{' '}
              <span className="developer-name">Inassona Sow</span>
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
