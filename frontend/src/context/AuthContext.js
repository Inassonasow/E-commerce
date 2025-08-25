import React, { createContext, useContext, useState, useEffect } from 'react';
import axios from 'axios';

// Création du contexte d'authentification
const AuthContext = createContext();

// Hook personnalisé pour utiliser le contexte
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth doit être utilisé dans un AuthProvider');
  }
  return context;
};

// Configuration axios avec base URL
const API_BASE_URL = 'http://localhost:8000/api';

// Configuration des headers par défaut
axios.defaults.baseURL = API_BASE_URL;
axios.defaults.headers.common['Content-Type'] = 'application/json';

// Intercepteur pour ajouter le token d'authentification
axios.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Token ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Intercepteur pour gérer les erreurs d'authentification
axios.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('authToken');
      localStorage.removeItem('userData');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Vérifier si l'utilisateur est connecté au chargement
  useEffect(() => {
    checkAuthStatus();
  }, []);

  // Vérifier le statut d'authentification
  const checkAuthStatus = async () => {
    try {
      const token = localStorage.getItem('authToken');
      if (token) {
        const response = await axios.get('/auth/me/');
        setUser(response.data);
      }
    } catch (error) {
      console.error('Erreur lors de la vérification du statut:', error);
      localStorage.removeItem('authToken');
      localStorage.removeItem('userData');
    } finally {
      setLoading(false);
    }
  };

  // Connexion utilisateur
  const login = async (email, password) => {
    try {
      setError(null);
      setLoading(true);
      
      const response = await axios.post('/auth/login/', {
        email,
        password
      });

      // Vérifier si la réponse contient les données attendues
      if (response.data && response.data.token) {
        const { token, user: userData } = response.data;
        
        // Sauvegarder le token et les données utilisateur
        localStorage.setItem('authToken', token);
        localStorage.setItem('userData', JSON.stringify(userData));
        
        setUser(userData);
        setError(null);
        
        return { success: true, user: userData };
      } else {
        throw new Error('Réponse invalide du serveur');
      }
    } catch (error) {
      console.error('Erreur de connexion:', error);
      
      let errorMessage = 'Erreur de connexion';
      
      if (error.response) {
        // Erreur de réponse du serveur
        if (error.response.status === 400) {
          errorMessage = error.response.data?.error || 
                        error.response.data?.non_field_errors?.[0] || 
                        'Email ou mot de passe incorrect';
        } else if (error.response.status === 401) {
          errorMessage = 'Email ou mot de passe incorrect';
        } else if (error.response.status === 500) {
          errorMessage = 'Erreur du serveur. Veuillez réessayer plus tard.';
        } else {
          errorMessage = error.response.data?.error || 'Erreur de connexion';
        }
      } else if (error.request) {
        // Erreur de réseau
        errorMessage = 'Impossible de se connecter au serveur. Vérifiez votre connexion internet.';
      } else {
        // Erreur de code
        errorMessage = error.message || 'Erreur inattendue';
      }
      
      setError(errorMessage);
      return { success: false, error: errorMessage };
    } finally {
      setLoading(false);
    }
  };

  // Inscription utilisateur
  const register = async (userData) => {
    try {
      setError(null);
      setLoading(true);
      
      const response = await axios.post('/auth/register/', userData);
      
      const { token, user: newUser } = response.data;
      
      // Sauvegarder le token et les données utilisateur
      localStorage.setItem('authToken', token);
      localStorage.setItem('userData', JSON.stringify(newUser));
      
      setUser(newUser);
      
      return { success: true, user: newUser };
    } catch (error) {
      const errorMessage = error.response?.data?.error || 
                          Object.values(error.response?.data || {})[0]?.[0] || 
                          'Erreur d\'inscription';
      setError(errorMessage);
      return { success: false, error: errorMessage };
    } finally {
      setLoading(false);
    }
  };

  // Déconnexion utilisateur
  const logout = () => {
    try {
      // Appel API pour déconnexion (optionnel)
      axios.post('/auth/logout/').catch(console.error);
    } catch (error) {
      console.error('Erreur lors de la déconnexion:', error);
    } finally {
      // Nettoyer le stockage local
      localStorage.removeItem('authToken');
      localStorage.removeItem('userData');
      setUser(null);
      setError(null);
    }
  };

  // Mise à jour du profil utilisateur
  const updateProfile = async (profileData) => {
    try {
      setError(null);
      setLoading(true);
      
      const response = await axios.put('/auth/profile/', profileData);
      const updatedUser = response.data;
      
      // Mettre à jour l'utilisateur local et le stockage
      setUser(updatedUser);
      localStorage.setItem('userData', JSON.stringify(updatedUser));
      
      return { success: true, user: updatedUser };
    } catch (error) {
      const errorMessage = error.response?.data?.error || 
                          Object.values(error.response?.data || {})[0]?.[0] || 
                          'Erreur de mise à jour du profil';
      setError(errorMessage);
      return { success: false, error: errorMessage };
    } finally {
      setLoading(false);
    }
  };

  // Vérifier si l'utilisateur est connecté
  const isAuthenticated = !!user;

  // Vérifier si l'utilisateur est admin
  const isAdmin = user?.is_superuser || false;

  // Obtenir le niveau de fidélité
  const getLoyaltyLevel = () => {
    if (!user) return null;
    
    const points = user.loyalty_points || 0;
    if (points >= 10000) return 'DIAMOND';
    if (points >= 5000) return 'GOLD';
    if (points >= 1000) return 'SILVER';
    return 'BRONZE';
  };

  // Obtenir la couleur du niveau de fidélité
  const getLoyaltyColor = (level) => {
    switch (level) {
      case 'DIAMOND': return '#B9F2FF';
      case 'GOLD': return '#FFD700';
      case 'SILVER': return '#C0C0C0';
      case 'BRONZE': return '#CD7F32';
      default: return '#6B7280';
    }
  };

  const value = {
    user,
    loading,
    error,
    isAuthenticated,
    isAdmin,
    login,
    register,
    logout,
    updateProfile,
    getLoyaltyLevel,
    getLoyaltyColor,
    checkAuthStatus
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};
