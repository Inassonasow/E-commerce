import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import './Profile.css';

const Profile = () => {
  const { user, updateProfile, getLoyaltyLevel, getLoyaltyColor } = useAuth();
  const [isEditing, setIsEditing] = useState(false);
  const [formData, setFormData] = useState({
    first_name: user?.first_name || '',
    last_name: user?.last_name || '',
    phone: user?.phone || '',
    address: user?.address || '',
    city: user?.city || '',
    postal_code: user?.postal_code || '',
    country: user?.country || 'Sénégal',
    language: user?.language || 'fr',
    currency: user?.currency || 'FCFA',
    birth_date: user?.birth_date || '',
    gender: user?.gender || ''
  });
  const [isLoading, setIsLoading] = useState(false);
  const [message, setMessage] = useState('');

  // Gestion des changements de formulaire
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  // Activer le mode édition
  const handleEdit = () => {
    setIsEditing(true);
    setMessage('');
  };

  // Annuler les modifications
  const handleCancel = () => {
    setFormData({
      first_name: user?.first_name || '',
      last_name: user?.last_name || '',
      phone: user?.phone || '',
      address: user?.address || '',
      city: user?.city || '',
      postal_code: user?.postal_code || '',
      country: user?.country || 'Sénégal',
      language: user?.language || 'fr',
      currency: user?.currency || 'FCFA',
      birth_date: user?.birth_date || '',
      gender: user?.gender || ''
    });
    setIsEditing(false);
    setMessage('');
  };

  // Sauvegarder les modifications
  const handleSave = async () => {
    setIsLoading(true);
    setMessage('');

    try {
      const result = await updateProfile(formData);
      
      if (result.success) {
        setMessage('✅ Profil mis à jour avec succès !');
        setIsEditing(false);
      } else {
        setMessage(`❌ Erreur : ${result.error}`);
      }
    } catch (error) {
      setMessage('❌ Erreur lors de la mise à jour du profil');
    } finally {
      setIsLoading(false);
    }
  };

  // Obtenir le niveau de fidélité
  const loyaltyLevel = getLoyaltyLevel();
  const loyaltyColor = getLoyaltyColor(loyaltyLevel);

  if (!user) {
    return (
      <div className="profile-container">
        <div className="profile-card">
          <div className="loading-message">Chargement du profil...</div>
        </div>
      </div>
    );
  }

  return (
    <div className="profile-container">
      <div className="profile-card">
        {/* En-tête du profil */}
        <div className="profile-header">
          <div className="profile-avatar">
            <span className="avatar-icon">👤</span>
          </div>
          <div className="profile-info">
            <h1 className="profile-name">
              {user.first_name} {user.last_name}
            </h1>
            <p className="profile-email">{user.email}</p>
            <div className="loyalty-info">
              <div className="loyalty-badge" style={{ borderColor: loyaltyColor }}>
                <span className="loyalty-icon">⭐</span>
                <span className="loyalty-level">{loyaltyLevel}</span>
                <span className="loyalty-points">{user.loyalty_points || 0} pts</span>
              </div>
            </div>
          </div>
          <div className="profile-actions">
            {!isEditing ? (
              <button onClick={handleEdit} className="edit-btn">
                ✏️ Modifier
              </button>
            ) : (
              <div className="edit-actions">
                <button onClick={handleSave} className="save-btn" disabled={isLoading}>
                  {isLoading ? '💾 Sauvegarde...' : '💾 Sauvegarder'}
                </button>
                <button onClick={handleCancel} className="cancel-btn">
                  ❌ Annuler
                </button>
              </div>
            )}
          </div>
        </div>

        {/* Message de statut */}
        {message && (
          <div className={`status-message ${message.includes('✅') ? 'success' : 'error'}`}>
            {message}
          </div>
        )}

        {/* Contenu du profil */}
        <div className="profile-content">
          {/* Informations personnelles */}
          <div className="profile-section">
            <h3 className="section-title">👤 Informations personnelles</h3>
            <div className="form-grid">
              <div className="form-group">
                <label className="form-label">Prénom</label>
                {isEditing ? (
                  <input
                    type="text"
                    name="first_name"
                    value={formData.first_name}
                    onChange={handleChange}
                    className="form-input"
                  />
                ) : (
                  <div className="info-value">{user.first_name || 'Non renseigné'}</div>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Nom de famille</label>
                {isEditing ? (
                  <input
                    type="text"
                    name="last_name"
                    value={formData.last_name}
                    onChange={handleChange}
                    className="form-input"
                  />
                ) : (
                  <div className="info-value">{user.last_name || 'Non renseigné'}</div>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Téléphone</label>
                {isEditing ? (
                  <input
                    type="tel"
                    name="phone"
                    value={formData.phone}
                    onChange={handleChange}
                    className="form-input"
                    placeholder="+221 77 123 45 67"
                  />
                ) : (
                  <div className="info-value">{user.phone || 'Non renseigné'}</div>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Genre</label>
                {isEditing ? (
                  <select
                    name="gender"
                    value={formData.gender}
                    onChange={handleChange}
                    className="form-input"
                  >
                    <option value="">Sélectionner</option>
                    <option value="M">Masculin</option>
                    <option value="F">Féminin</option>
                    <option value="O">Autre</option>
                  </select>
                ) : (
                  <div className="info-value">
                    {user.gender === 'M' ? 'Masculin' : 
                     user.gender === 'F' ? 'Féminin' : 
                     user.gender === 'O' ? 'Autre' : 'Non renseigné'}
                  </div>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Date de naissance</label>
                {isEditing ? (
                  <input
                    type="date"
                    name="birth_date"
                    value={formData.birth_date}
                    onChange={handleChange}
                    className="form-input"
                  />
                ) : (
                  <div className="info-value">
                    {user.birth_date ? new Date(user.birth_date).toLocaleDateString('fr-FR') : 'Non renseigné'}
                  </div>
                )}
              </div>
            </div>
          </div>

          {/* Adresse */}
          <div className="profile-section">
            <h3 className="section-title">📍 Adresse de livraison</h3>
            <div className="form-grid">
              <div className="form-group full-width">
                <label className="form-label">Adresse complète</label>
                {isEditing ? (
                  <textarea
                    name="address"
                    value={formData.address}
                    onChange={handleChange}
                    className="form-input"
                    rows="3"
                    placeholder="Votre adresse complète"
                  />
                ) : (
                  <div className="info-value">{user.address || 'Non renseigné'}</div>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Ville</label>
                {isEditing ? (
                  <input
                    type="text"
                    name="city"
                    value={formData.city}
                    onChange={handleChange}
                    className="form-input"
                    placeholder="Votre ville"
                  />
                ) : (
                  <div className="info-value">{user.city || 'Non renseigné'}</div>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Code postal</label>
                {isEditing ? (
                  <input
                    type="text"
                    name="postal_code"
                    value={formData.postal_code}
                    onChange={handleChange}
                    className="form-input"
                    placeholder="Code postal"
                  />
                ) : (
                  <div className="info-value">{user.postal_code || 'Non renseigné'}</div>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Pays</label>
                {isEditing ? (
                  <select
                    name="country"
                    value={formData.country}
                    onChange={handleChange}
                    className="form-input"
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
                ) : (
                  <div className="info-value">{user.country || 'Non renseigné'}</div>
                )}
              </div>
            </div>
          </div>

          {/* Préférences */}
          <div className="profile-section">
            <h3 className="section-title">⚙️ Préférences</h3>
            <div className="form-grid">
              <div className="form-group">
                <label className="form-label">Langue préférée</label>
                {isEditing ? (
                  <select
                    name="language"
                    value={formData.language}
                    onChange={handleChange}
                    className="form-input"
                  >
                    <option value="fr">Français</option>
                    <option value="en">English</option>
                    <option value="wo">Wolof</option>
                  </select>
                ) : (
                  <div className="info-value">
                    {user.language === 'fr' ? 'Français' : 
                     user.language === 'en' ? 'English' : 
                     user.language === 'wo' ? 'Wolof' : 'Français'}
                  </div>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Devise préférée</label>
                {isEditing ? (
                  <select
                    name="currency"
                    value={formData.currency}
                    onChange={handleChange}
                    className="form-input"
                  >
                    <option value="FCFA">Franc CFA (FCFA)</option>
                    <option value="EUR">Euro (EUR)</option>
                    <option value="USD">Dollar US (USD)</option>
                  </select>
                ) : (
                  <div className="info-value">{user.currency || 'FCFA'}</div>
                )}
              </div>
            </div>
          </div>

          {/* Statistiques de fidélité */}
          <div className="profile-section">
            <h3 className="section-title">🎯 Programme de fidélité</h3>
            <div className="loyalty-stats">
              <div className="loyalty-card">
                <div className="loyalty-icon-large">⭐</div>
                <div className="loyalty-details">
                  <h4>Niveau actuel</h4>
                  <div className="loyalty-level-large" style={{ color: loyaltyColor }}>
                    {loyaltyLevel}
                  </div>
                </div>
              </div>

              <div className="loyalty-card">
                <div className="loyalty-icon-large">🏆</div>
                <div className="loyalty-details">
                  <h4>Points totaux</h4>
                  <div className="loyalty-points-large">
                    {user.loyalty_points || 0} pts
                  </div>
                </div>
              </div>

              <div className="loyalty-card">
                <div className="loyalty-icon-large">🎯</div>
                <div className="loyalty-details">
                  <h4>Prochain niveau</h4>
                  <div className="next-level-info">
                    {loyaltyLevel === 'BRONZE' ? 'SILVER (1000 pts)' :
                     loyaltyLevel === 'SILVER' ? 'GOLD (5000 pts)' :
                     loyaltyLevel === 'GOLD' ? 'DIAMOND (10000 pts)' : 'Niveau maximum !'}
                  </div>
                </div>
              </div>
            </div>

            {/* Barre de progression */}
            <div className="loyalty-progress">
              <div className="progress-info">
                <span>Progression vers le prochain niveau</span>
                <span className="progress-percentage">
                  {loyaltyLevel === 'BRONZE' ? Math.min((user.loyalty_points || 0) / 1000 * 100, 100).toFixed(0) :
                   loyaltyLevel === 'SILVER' ? Math.min((user.loyalty_points || 0) / 5000 * 100, 100).toFixed(0) :
                   loyaltyLevel === 'GOLD' ? Math.min((user.loyalty_points || 0) / 10000 * 100, 100).toFixed(0) : 100}%
                </span>
              </div>
              <div className="progress-bar">
                <div 
                  className="progress-fill" 
                  style={{ 
                    backgroundColor: loyaltyColor,
                    width: `${loyaltyLevel === 'BRONZE' ? Math.min((user.loyalty_points || 0) / 1000, 1) * 100 :
                            loyaltyLevel === 'SILVER' ? Math.min((user.loyalty_points || 0) / 5000, 1) * 100 :
                            loyaltyLevel === 'GOLD' ? Math.min((user.loyalty_points || 0) / 10000, 1) * 100 : 100}%`
                  }}
                ></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Profile;






