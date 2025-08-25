import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import './Login.css';

const Login = () => {
  const [formData, setFormData] = useState({
    email: '',
    password: ''
  });
  const [showPassword, setShowPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  
  const { login, error } = useAuth();
  const navigate = useNavigate();

  // Gestion des changements de formulaire
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  // Gestion de la soumission du formulaire
  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!formData.email || !formData.password) {
      return;
    }

    setIsLoading(true);
    
    try {
      const result = await login(formData.email, formData.password);
      
      if (result.success) {
        // Redirection vers la page d'accueil après connexion
        navigate('/');
      }
    } catch (error) {
      console.error('Erreur de connexion:', error);
    } finally {
      setIsLoading(false);
    }
  };

  // Gestion de la démo rapide
  const handleDemoLogin = async () => {
    setIsLoading(true);
    
    try {
      const result = await login('test@example.com', 'test123');
      
      if (result.success) {
        navigate('/');
      }
    } catch (error) {
      console.error('Erreur de connexion demo:', error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="login-container">
      <div className="login-card">
        {/* En-tête */}
        <div className="login-header">
          <div className="logo-container">
            <div className="logo-icon">🛒</div>
            <h1 className="logo-text">E-Commerce</h1>
          </div>
          <h2 className="welcome-text">Bon retour !</h2>
          <p className="subtitle">Connectez-vous à votre compte pour continuer</p>
        </div>

        {/* Formulaire de connexion */}
        <form onSubmit={handleSubmit} className="login-form">
          {/* Champ Email */}
          <div className="form-group">
            <label htmlFor="email" className="form-label">
              📧 Adresse email
            </label>
            <input
              type="email"
              id="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              className="form-input"
              placeholder="votre@email.com"
              required
              disabled={isLoading}
            />
          </div>

          {/* Champ Mot de passe */}
          <div className="form-group">
            <label htmlFor="password" className="form-label">
              🔒 Mot de passe
            </label>
            <div className="password-input-container">
              <input
                type={showPassword ? 'text' : 'password'}
                id="password"
                name="password"
                value={formData.password}
                onChange={handleChange}
                className="form-input password-input"
                placeholder="Votre mot de passe"
                required
                disabled={isLoading}
              />
              <button
                type="button"
                className="password-toggle"
                onClick={() => setShowPassword(!showPassword)}
                disabled={isLoading}
              >
                {showPassword ? '🙈' : '👁️'}
              </button>
            </div>
          </div>

          {/* Message d'erreur */}
          {error && (
            <div className="error-message">
              ❌ {error}
            </div>
          )}

          {/* Bouton de connexion */}
          <button
            type="submit"
            className="login-button"
            disabled={isLoading || !formData.email || !formData.password}
          >
            {isLoading ? (
              <>
                <span className="loading-spinner"></span>
                Connexion en cours...
              </>
            ) : (
              <>
                🚀 Se connecter
              </>
            )}
          </button>

          {/* Bouton de connexion demo */}
          <button
            type="button"
            className="demo-button"
            onClick={handleDemoLogin}
            disabled={isLoading}
          >
            🎯 Connexion rapide (Demo)
          </button>
        </form>

        {/* Liens utiles */}
        <div className="login-footer">
          <p className="no-account">
            Pas encore de compte ?{' '}
            <Link to="/register" className="register-link">
              Créer un compte
            </Link>
          </p>
          
          <div className="demo-accounts">
            <h4>🔑 Comptes de démonstration :</h4>
            <div className="demo-account">
              <strong>Utilisateur :</strong> test@example.com / test123
            </div>
            <div className="demo-account">
              <strong>Admin :</strong> admin@example.com / admin123
            </div>
          </div>
        </div>

        {/* Informations supplémentaires */}
        <div className="features-preview">
          <h4>✨ Fonctionnalités disponibles :</h4>
          <ul className="features-list">
            <li>🛍️ Panier d'achat intelligent</li>
            <li>⭐ Système de points de fidélité</li>
            <li>📱 Interface responsive moderne</li>
            <li>🔐 Authentification sécurisée</li>
            <li>💳 Paiements multiples (Orange Money, Wave, etc.)</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default Login;






