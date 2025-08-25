import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import './Register.css';

const Register = () => {
  const [formData, setFormData] = useState({
    username: '',
    email: '',
    password: '',
    confirmPassword: '',
    first_name: '',
    last_name: '',
    phone: '',
    address: '',
    city: '',
    postal_code: '',
    country: 'Sénégal',
    language: 'fr',
    currency: 'FCFA',
    birth_date: '',
    gender: ''
  });
  
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [errors, setErrors] = useState({});
  
  const { register, error } = useAuth();
  const navigate = useNavigate();

  // Gestion des changements de formulaire
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    
    // Effacer l'erreur du champ modifié
    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: ''
      }));
    }
  };

  // Validation du formulaire
  const validateForm = () => {
    const newErrors = {};

    // Validation des champs requis
    if (!formData.username.trim()) {
      newErrors.username = 'Le nom d\'utilisateur est requis';
    } else if (formData.username.length < 3) {
      newErrors.username = 'Le nom d\'utilisateur doit contenir au moins 3 caractères';
    }

    if (!formData.email.trim()) {
      newErrors.email = 'L\'email est requis';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = 'L\'email n\'est pas valide';
    }

    if (!formData.password) {
      newErrors.password = 'Le mot de passe est requis';
    } else if (formData.password.length < 8) {
      newErrors.password = 'Le mot de passe doit contenir au moins 8 caractères';
    } else if (formData.password === 'test123' || formData.password === 'password' || formData.password === '12345678') {
      newErrors.password = 'Ce mot de passe est trop courant, choisissez-en un plus sécurisé';
    }

    if (formData.password !== formData.confirmPassword) {
      newErrors.confirmPassword = 'Les mots de passe ne correspondent pas';
    }

    if (!formData.first_name.trim()) {
      newErrors.first_name = 'Le prénom est requis';
    }

    if (!formData.last_name.trim()) {
      newErrors.last_name = 'Le nom de famille est requis';
    }

    if (formData.phone && !/^\+?[\d\s-]{9,15}$/.test(formData.phone)) {
      newErrors.phone = 'Le numéro de téléphone n\'est pas valide';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  // Gestion de la soumission du formulaire
  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    setIsLoading(true);
    
    try {
      // Préparer les données pour l'API
      const userData = {
        username: formData.username,
        email: formData.email,
        password: formData.password,
        password_confirm: formData.confirmPassword, // Ajout du champ manquant
        first_name: formData.first_name,
        last_name: formData.last_name,
        phone: formData.phone || '',
        address: formData.address || '',
        city: formData.city || '',
        postal_code: formData.postal_code || '',
        country: formData.country,
        language: formData.language,
        currency: formData.currency,
        birth_date: formData.birth_date || null,
        gender: formData.gender || ''
      };

      const result = await register(userData);
      
      if (result.success) {
        // Redirection vers la page d'accueil après inscription
        navigate('/');
      }
    } catch (error) {
      console.error('Erreur d\'inscription:', error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="register-container">
      <div className="register-card">
        {/* En-tête */}
        <div className="register-header">
          <div className="logo-container">
            <div className="logo-icon">🛒</div>
            <h1 className="logo-text">E-Commerce</h1>
          </div>
          <h2 className="welcome-text">Créer votre compte</h2>
          <p className="subtitle">Rejoignez-nous et commencez à gagner des points de fidélité !</p>
        </div>

        {/* Formulaire d'inscription */}
        <form onSubmit={handleSubmit} className="register-form">
          {/* Informations de base */}
          <div className="form-section">
            <h3 className="section-title">👤 Informations de base</h3>
            <div className="form-row">
              <div className="form-group">
                <label htmlFor="username" className="form-label">
                  🏷️ Nom d'utilisateur *
                </label>
                <input
                  type="text"
                  id="username"
                  name="username"
                  value={formData.username}
                  onChange={handleChange}
                  className={`form-input ${errors.username ? 'error' : ''}`}
                  placeholder="Votre nom d'utilisateur"
                  required
                  disabled={isLoading}
                />
                {errors.username && <span className="field-error">{errors.username}</span>}
              </div>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label htmlFor="first_name" className="form-label">
                  📝 Prénom *
                </label>
                <input
                  type="text"
                  id="first_name"
                  name="first_name"
                  value={formData.first_name}
                  onChange={handleChange}
                  className={`form-input ${errors.first_name ? 'error' : ''}`}
                  placeholder="Votre prénom"
                  required
                  disabled={isLoading}
                />
                {errors.first_name && <span className="field-error">{errors.first_name}</span>}
              </div>

              <div className="form-group">
                <label htmlFor="last_name" className="form-label">
                  📝 Nom de famille *
                </label>
                <input
                  type="text"
                  id="last_name"
                  name="last_name"
                  value={formData.last_name}
                  onChange={handleChange}
                  className={`form-input ${errors.last_name ? 'error' : ''}`}
                  placeholder="Votre nom de famille"
                  required
                  disabled={isLoading}
                />
                {errors.last_name && <span className="field-error">{errors.last_name}</span>}
              </div>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label htmlFor="email" className="form-label">
                  📧 Adresse email *
                </label>
                <input
                  type="email"
                  id="email"
                  name="email"
                  value={formData.email}
                  onChange={handleChange}
                  className={`form-input ${errors.email ? 'error' : ''}`}
                  placeholder="votre@email.com"
                  required
                  disabled={isLoading}
                />
                {errors.email && <span className="field-error">{errors.email}</span>}
              </div>

              <div className="form-group">
                <label htmlFor="phone" className="form-label">
                  📱 Téléphone
                </label>
                <input
                  type="tel"
                  id="phone"
                  name="phone"
                  value={formData.phone}
                  onChange={handleChange}
                  className={`form-input ${errors.phone ? 'error' : ''}`}
                  placeholder="+221 77 123 45 67"
                  disabled={isLoading}
                />
                {errors.phone && <span className="field-error">{errors.phone}</span>}
              </div>
            </div>
          </div>

          {/* Sécurité */}
          <div className="form-section">
            <h3 className="section-title">🔒 Sécurité</h3>
            <div className="form-row">
              <div className="form-group">
                <label htmlFor="password" className="form-label">
                  🔑 Mot de passe *
                </label>
                <div className="password-input-container">
                  <input
                    type={showPassword ? 'text' : 'password'}
                    id="password"
                    name="password"
                    value={formData.password}
                    onChange={handleChange}
                    className={`form-input password-input ${errors.password ? 'error' : ''}`}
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
                {errors.password && <span className="field-error">{errors.password}</span>}
              </div>

              <div className="form-group">
                <label htmlFor="confirmPassword" className="form-label">
                  🔑 Confirmer le mot de passe *
                </label>
                <div className="password-input-container">
                  <input
                    type={showConfirmPassword ? 'text' : 'password'}
                    id="confirmPassword"
                    name="confirmPassword"
                    value={formData.confirmPassword}
                    onChange={handleChange}
                    className={`form-input password-input ${errors.confirmPassword ? 'error' : ''}`}
                    placeholder="Confirmez votre mot de passe"
                    required
                    disabled={isLoading}
                  />
                  <button
                    type="button"
                    className="password-toggle"
                    onClick={() => setShowConfirmPassword(!showConfirmPassword)}
                    disabled={isLoading}
                  >
                    {showConfirmPassword ? '🙈' : '👁️'}
                  </button>
                </div>
                {errors.confirmPassword && <span className="field-error">{errors.confirmPassword}</span>}
              </div>
            </div>
          </div>

          {/* Adresse */}
          <div className="form-section">
            <h3 className="section-title">📍 Adresse de livraison</h3>
            <div className="form-row">
              <div className="form-group full-width">
                <label htmlFor="address" className="form-label">
                  🏠 Adresse complète
                </label>
                <textarea
                  id="address"
                  name="address"
                  value={formData.address}
                  onChange={handleChange}
                  className="form-input"
                  placeholder="Votre adresse complète"
                  rows="3"
                  disabled={isLoading}
                />
              </div>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label htmlFor="city" className="form-label">
                  🏙️ Ville
                </label>
                <input
                  type="text"
                  id="city"
                  name="city"
                  value={formData.city}
                  onChange={handleChange}
                  className="form-input"
                  placeholder="Votre ville"
                  disabled={isLoading}
                />
              </div>

              <div className="form-group">
                <label htmlFor="postal_code" className="form-label">
                  📮 Code postal
                </label>
                <input
                  type="text"
                  id="postal_code"
                  name="postal_code"
                  value={formData.postal_code}
                  onChange={handleChange}
                  className="form-input"
                  placeholder="Code postal"
                  disabled={isLoading}
                />
              </div>

              <div className="form-group">
                <label htmlFor="country" className="form-label">
                  🌍 Pays
                </label>
                <select
                  id="country"
                  name="country"
                  value={formData.country}
                  onChange={handleChange}
                  className="form-input"
                  disabled={isLoading}
                >
                  <option value="Sénégal">Sénégal</option>
                  <option value="Mali">Mali</option>
                  <option value="Burkina Faso">Burkina Faso</option>
                  <option value="Côte d'Ivoire">Côte d'Ivoire</option>
                  <option value="Togo">Togo</option>
                  <option value="Bénin">Bénin</option>
                  <option value="Niger">Niger</option>
                  <option value="Guinée-Bissau">Guinée-Bissau</option>
                </select>
              </div>
            </div>
          </div>

          {/* Préférences */}
          <div className="form-section">
            <h3 className="section-title">⚙️ Préférences</h3>
            <div className="form-row">
              <div className="form-group">
                <label htmlFor="language" className="form-label">
                  🗣️ Langue préférée
                </label>
                <select
                  id="language"
                  name="language"
                  value={formData.language}
                  onChange={handleChange}
                  className="form-input"
                  disabled={isLoading}
                >
                  <option value="fr">Français</option>
                  <option value="en">English</option>
                  <option value="wo">Wolof</option>
                </select>
              </div>

              <div className="form-group">
                <label htmlFor="currency" className="form-label">
                  💰 Devise préférée
                </label>
                <select
                  id="currency"
                  name="currency"
                  value={formData.currency}
                  onChange={handleChange}
                  className="form-input"
                  disabled={isLoading}
                >
                  <option value="FCFA">Franc CFA (FCFA)</option>
                  <option value="EUR">Euro (EUR)</option>
                  <option value="USD">Dollar US (USD)</option>
                </select>
              </div>

              <div className="form-group">
                <label htmlFor="gender" className="form-label">
                  👥 Genre
                </label>
                <select
                  id="gender"
                  name="gender"
                  value={formData.gender}
                  onChange={handleChange}
                  className="form-input"
                  disabled={isLoading}
                >
                  <option value="">Sélectionner</option>
                  <option value="M">Masculin</option>
                  <option value="F">Féminin</option>
                  <option value="O">Autre</option>
                </select>
              </div>
            </div>

            <div className="form-row">
              <div className="form-group">
                <label htmlFor="birth_date" className="form-label">
                  🎂 Date de naissance
                </label>
                <input
                  type="date"
                  id="birth_date"
                  name="birth_date"
                  value={formData.birth_date}
                  onChange={handleChange}
                  className="form-input"
                  disabled={isLoading}
                />
              </div>
            </div>
          </div>

          {/* Message d'erreur global */}
          {error && (
            <div className="error-message">
              ❌ {error}
            </div>
          )}

          {/* Bouton d'inscription */}
          <button
            type="submit"
            className="register-button"
            disabled={isLoading}
          >
            {isLoading ? (
              <>
                <span className="loading-spinner"></span>
                Création du compte...
              </>
            ) : (
              <>
                ✨ Créer mon compte
              </>
            )}
          </button>
        </form>

        {/* Liens utiles */}
        <div className="register-footer">
          <p className="have-account">
            Déjà un compte ?{' '}
            <Link to="/login" className="login-link">
              Se connecter
            </Link>
          </p>
          
          <div className="benefits-preview">
            <h4>🎁 Avantages de l'inscription :</h4>
            <ul className="benefits-list">
              <li>⭐ Points de fidélité sur chaque achat</li>
              <li>🎯 Niveaux de fidélité (Bronze, Argent, Or, Diamant)</li>
              <li>📱 Suivi des commandes en temps réel</li>
              <li>💳 Méthodes de paiement locales (Orange Money, Wave)</li>
              <li>🚚 Livraison rapide au Sénégal</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Register;


