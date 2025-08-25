import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { useCart } from '../context/CartContext';
import './Navigation.css';

const Navigation = () => {
  const { user, isAuthenticated, logout, getLoyaltyLevel, getLoyaltyColor } = useAuth();
  const { items: cartItems } = useCart();
  const navigate = useNavigate();

  // Gestion de la déconnexion
  const handleLogout = () => {
    logout();
    navigate('/');
  };

  // Calculer le nombre total d'articles dans le panier
  const totalItems = cartItems ? cartItems.reduce((total, item) => total + item.quantity, 0) : 0;

  // Obtenir le niveau de fidélité
  const loyaltyLevel = getLoyaltyLevel();
  const loyaltyColor = getLoyaltyColor(loyaltyLevel);

  return (
    <nav className="navigation">
      <div className="nav-container">
        {/* Logo et nom du site */}
        <div className="nav-brand">
          <Link to="/" className="brand-link">
            <span className="brand-icon">🛒</span>
            <span className="brand-text">E-Commerce</span>
          </Link>
        </div>

        {/* Navigation principale */}
        <div className="nav-menu">
          <Link to="/" className="nav-link">
            🏠 Accueil
          </Link>
          
          {isAuthenticated && (
            <Link to="/profile" className="nav-link">
              👤 Profil
            </Link>
          )}
        </div>

        {/* Actions utilisateur */}
        <div className="nav-actions">
          {/* Panier */}
          {isAuthenticated && (
            <Link to="/cart" className="cart-link">
              <span className="cart-icon">🛍️</span>
              <span className="cart-text">Panier</span>
              {totalItems > 0 && (
                <span className="cart-badge">{totalItems}</span>
              )}
            </Link>
          )}

          {/* Informations utilisateur connecté */}
          {isAuthenticated ? (
            <div className="user-menu">
              <div className="user-info">
                <span className="user-avatar">👤</span>
                <div className="user-details">
                  <span className="user-name">{user?.first_name || user?.username || 'Utilisateur'}</span>
                  {loyaltyLevel && (
                    <div className="loyalty-badge" style={{ borderColor: loyaltyColor }}>
                      <span className="loyalty-icon">⭐</span>
                      <span className="loyalty-level">{loyaltyLevel}</span>
                      <span className="loyalty-points">{user?.loyalty_points || 0} pts</span>
                    </div>
                  )}
                </div>
              </div>
              
              <div className="user-actions">
                <button onClick={handleLogout} className="logout-btn">
                  🚪 Déconnexion
                </button>
              </div>
            </div>
          ) : (
            /* Boutons de connexion/inscription */
            <div className="auth-buttons">
              <Link to="/login" className="auth-btn login-btn">
                🔐 Connexion
              </Link>
              <Link to="/register" className="auth-btn register-btn">
                ✨ Inscription
              </Link>
            </div>
          )}
        </div>
      </div>

      {/* Barre de progression de fidélité (si connecté) */}
      {isAuthenticated && loyaltyLevel && (
        <div className="loyalty-progress">
          <div className="progress-container">
            <div className="progress-bar">
              <div 
                className="progress-fill" 
                style={{ 
                  backgroundColor: loyaltyColor,
                  width: `${Math.min((user?.loyalty_points || 0) / 100, 1) * 100}%`
                }}
              ></div>
            </div>
            <div className="progress-text">
              <span>Prochain niveau : </span>
              <span className="next-level">
                {loyaltyLevel === 'BRONZE' ? 'SILVER (1000 pts)' :
                 loyaltyLevel === 'SILVER' ? 'GOLD (5000 pts)' :
                 loyaltyLevel === 'GOLD' ? 'DIAMOND (10000 pts)' : 'Niveau maximum atteint !'}
              </span>
            </div>
          </div>
        </div>
      )}
    </nav>
  );
};

export default Navigation;


