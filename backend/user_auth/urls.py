from django.urls import path
from . import views

app_name = 'user_auth'

urlpatterns = [
    # === AUTHENTIFICATION DE BASE ===
    
    # Inscription d'un nouvel utilisateur
    path('register/', views.UserRegistrationView.as_view(), name='user-register'),
    
    # Connexion utilisateur
    path('login/', views.UserLoginView.as_view(), name='user-login'),
    
    # Déconnexion utilisateur
    path('logout/', views.UserLogoutView.as_view(), name='user-logout'),
    
    # === GESTION DU PROFIL ===
    
    # Consulter et modifier le profil
    path('profile/', views.UserProfileView.as_view(), name='user-profile'),
    
    # Détails complets de l'utilisateur
    path('me/', views.UserDetailView.as_view(), name='user-detail'),
    
    # === GESTION DES MOTS DE PASSE ===
    
    # Changer le mot de passe (utilisateur connecté)
    path('change-password/', views.PasswordChangeView.as_view(), name='change-password'),
    
    # Demande de réinitialisation de mot de passe
    path('reset-password/', views.PasswordResetRequestView.as_view(), name='reset-password-request'),
    
    # Confirmation de réinitialisation de mot de passe
    path('reset-password/confirm/', views.PasswordResetConfirmView.as_view(), name='reset-password-confirm'),
    
    # === SÉCURITÉ ET SUIVI ===
    
    # Sessions utilisateur (historique des connexions)
    path('sessions/', views.UserSessionsView.as_view(), name='user-sessions'),
    
    # Vérification de l'email
    path('verify-email/', views.verify_email_view, name='verify-email'),
    
    # === PROGRAMME DE FIDÉLITÉ ===
    
    # Statistiques de fidélité (points, niveau, progression)
    path('loyalty-stats/', views.loyalty_stats_view, name='loyalty-stats'),
]






