from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from django.contrib.auth import login, logout
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import get_object_or_404
from datetime import timedelta
import uuid

from .models import User, UserProfile, UserSession, PasswordResetToken
from .serializers import (
    UserRegistrationSerializer, UserLoginSerializer, UserProfileSerializer,
    UserDetailSerializer, PasswordChangeSerializer, PasswordResetRequestSerializer,
    PasswordResetConfirmSerializer, UserSessionSerializer
)


class UserRegistrationView(generics.CreateAPIView):
    """
    Vue pour l'inscription d'un nouvel utilisateur
    Permet de créer un compte avec validation complète
    """
    
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        """Création d'un utilisateur avec gestion des erreurs"""
        
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            # Créer l'utilisateur
            user = serializer.save()
            
            # Générer un token d'authentification
            token, created = Token.objects.get_or_create(user=user)
            
            # Créer une session utilisateur pour le suivi
            self._create_user_session(user, request)
            
            # Envoyer un email de bienvenue (optionnel)
            self._send_welcome_email(user)
            
            return Response({
                'message': 'Compte créé avec succès ! Bienvenue ! 🎉',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'full_name': user.get_full_name()
                },
                'token': token.key,
                'loyalty_level': user.loyalty_level,
                'loyalty_points': user.loyalty_points
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'message': 'Erreur lors de la création du compte',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def _create_user_session(self, user, request):
        """Crée une session utilisateur pour le suivi"""
        try:
            # Détecter le type d'appareil
            user_agent = request.META.get('HTTP_USER_AGENT', '')
            device_type = 'DESKTOP'
            
            if 'Mobile' in user_agent:
                device_type = 'MOBILE'
            elif 'Tablet' in user_agent:
                device_type = 'TABLET'
            
            # Créer la session
            UserSession.objects.create(
                user=user,
                session_key=request.session.session_key or 'unknown',
                ip_address=self._get_client_ip(request),
                user_agent=user_agent,
                device_type=device_type
            )
        except Exception as e:
            # Logger l'erreur mais ne pas bloquer l'inscription
            print(f"Erreur lors de la création de la session: {e}")
    
    def _get_client_ip(self, request):
        """Récupère l'adresse IP du client"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    
    def _send_welcome_email(self, user):
        """Envoie un email de bienvenue"""
        try:
            subject = 'Bienvenue sur notre plateforme e-commerce ! 🎉'
            message = f"""
            Bonjour {user.get_full_name()} !
            
            Merci de vous être inscrit sur notre plateforme !
            
            Votre compte a été créé avec succès avec :
            - Nom d'utilisateur : {user.username}
            - Email : {user.email}
            - Niveau de fidélité : {user.loyalty_level}
            
            Commencez à faire vos achats et gagnez des points de fidélité !
            
            Cordialement,
            L'équipe e-commerce
            """
            
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=True
            )
        except Exception as e:
            # Logger l'erreur mais ne pas bloquer l'inscription
            print(f"Erreur lors de l'envoi de l'email de bienvenue: {e}")


class UserLoginView(generics.GenericAPIView):
    """
    Vue pour la connexion utilisateur
    Authentifie l'utilisateur et retourne un token
    """
    
    serializer_class = UserLoginSerializer
    permission_classes = [AllowAny]
    
    def post(self, request, *args, **kwargs):
        """Authentification de l'utilisateur"""
        
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            user = serializer.validated_data['user']
            
            # Connecter l'utilisateur
            login(request, user)
            
            # Créer ou récupérer le token d'authentification
            token, created = Token.objects.get_or_create(user=user)
            
            # Mettre à jour la dernière connexion
            user.last_login = timezone.now()
            user.last_login_ip = self._get_client_ip(request)
            user.save()
            
            # Créer une session utilisateur
            self._create_user_session(user, request)
            
            # Ajouter des points de fidélité pour la connexion (bonus quotidien)
            self._add_daily_login_bonus(user)
            
            return Response({
                'message': f'Connexion réussie ! Bienvenue {user.get_full_name()} ! 🎉',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'full_name': user.get_full_name(),
                    'loyalty_level': user.loyalty_level,
                    'loyalty_points': user.loyalty_points
                },
                'token': token.key
            }, status=status.HTTP_200_OK)
        
        return Response({
            'message': 'Identifiants invalides',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def _get_client_ip(self, request):
        """Récupère l'adresse IP du client"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
    
    def _create_user_session(self, user, request):
        """Crée une session utilisateur pour le suivi"""
        try:
            user_agent = request.META.get('HTTP_USER_AGENT', '')
            device_type = 'DESKTOP'
            
            if 'Mobile' in user_agent:
                device_type = 'MOBILE'
            elif 'Tablet' in user_agent:
                device_type = 'TABLET'
            
            UserSession.objects.create(
                user=user,
                session_key=request.session.session_key or 'unknown',
                ip_address=self._get_client_ip(request),
                user_agent=user_agent,
                device_type=device_type
            )
        except Exception as e:
            print(f"Erreur lors de la création de la session: {e}")
    
    def _add_daily_login_bonus(self, user):
        """Ajoute des points bonus pour la connexion quotidienne"""
        try:
            # Vérifier si l'utilisateur a déjà reçu un bonus aujourd'hui
            today = timezone.now().date()
            last_login_date = user.last_login.date() if user.last_login else None
            
            if last_login_date != today:
                # Ajouter 5 points pour la connexion quotidienne
                user.add_loyalty_points(5)
                
                return Response({
                    'bonus_message': '🎁 +5 points de fidélité pour votre connexion quotidienne !'
                })
        except Exception as e:
            print(f"Erreur lors de l'ajout du bonus: {e}")


class UserLogoutView(generics.GenericAPIView):
    """
    Vue pour la déconnexion utilisateur
    Déconnecte l'utilisateur et invalide le token
    """
    
    permission_classes = [IsAuthenticated]
    
    def post(self, request, *args, **kwargs):
        """Déconnexion de l'utilisateur"""
        
        try:
            # Marquer la session comme inactive
            UserSession.objects.filter(
                user=request.user,
                session_key=request.session.session_key
            ).update(is_active=False)
            
            # Supprimer le token d'authentification
            Token.objects.filter(user=request.user).delete()
            
            # Déconnecter l'utilisateur
            logout(request)
            
            return Response({
                'message': 'Déconnexion réussie ! À bientôt ! 👋'
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'message': 'Erreur lors de la déconnexion',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    Vue pour la gestion du profil utilisateur
    Permet de consulter et modifier les informations du profil
    """
    
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        """Récupère le profil de l'utilisateur connecté"""
        return self.request.user.profile
    
    def update(self, request, *args, **kwargs):
        """Mise à jour du profil avec validation"""
        
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        
        if serializer.is_valid():
            # Mettre à jour le profil
            serializer.save()
            
            return Response({
                'message': 'Profil mis à jour avec succès ! ✅',
                'profile': serializer.data
            }, status=status.HTTP_200_OK)
        
        return Response({
            'message': 'Erreur lors de la mise à jour du profil',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UserDetailView(generics.RetrieveAPIView):
    """
    Vue pour afficher les détails complets de l'utilisateur
    Inclut toutes les informations publiques et privées
    """
    
    serializer_class = UserDetailSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        """Récupère l'utilisateur connecté"""
        return self.request.user


class PasswordChangeView(generics.GenericAPIView):
    """
    Vue pour le changement de mot de passe
    Requiert l'ancien mot de passe pour la sécurité
    """
    
    serializer_class = PasswordChangeSerializer
    permission_classes = [IsAuthenticated]
    
    def post(self, request, *args, **kwargs):
        """Changement de mot de passe"""
        
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            user = request.user
            
            # Changer le mot de passe
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            
            # Supprimer tous les tokens existants (forcer la reconnexion)
            Token.objects.filter(user=user).delete()
            
            return Response({
                'message': 'Mot de passe modifié avec succès ! 🔐 Veuillez vous reconnecter.'
            }, status=status.HTTP_200_OK)
        
        return Response({
            'message': 'Erreur lors du changement de mot de passe',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class PasswordResetRequestView(generics.GenericAPIView):
    """
    Vue pour la demande de réinitialisation de mot de passe
    Envoie un email avec un token sécurisé
    """
    
    serializer_class = PasswordResetRequestSerializer
    permission_classes = [AllowAny]
    
    def post(self, request, *args, **kwargs):
        """Demande de réinitialisation de mot de passe"""
        
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            email = serializer.validated_data['email']
            user = User.objects.get(email=email)
            
            # Créer un token de réinitialisation
            reset_token = PasswordResetToken.objects.create(
                user=user,
                expires_at=timezone.now() + timedelta(hours=24)
            )
            
            # Envoyer l'email de réinitialisation
            self._send_reset_email(user, reset_token)
            
            return Response({
                'message': 'Email de réinitialisation envoyé ! 📧 Vérifiez votre boîte de réception.'
            }, status=status.HTTP_200_OK)
        
        return Response({
            'message': 'Erreur lors de la demande de réinitialisation',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def _send_reset_email(self, user, reset_token):
        """Envoie l'email de réinitialisation de mot de passe"""
        try:
            subject = 'Réinitialisation de votre mot de passe 🔐'
            message = f"""
            Bonjour {user.get_full_name()},
            
            Vous avez demandé la réinitialisation de votre mot de passe.
            
            Cliquez sur le lien suivant pour définir un nouveau mot de passe :
            {settings.FRONTEND_URL}/reset-password/{reset_token.token}
            
            Ce lien expire dans 24 heures.
            
            Si vous n'avez pas demandé cette réinitialisation, ignorez cet email.
            
            Cordialement,
            L'équipe e-commerce
            """
            
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=True
            )
        except Exception as e:
            print(f"Erreur lors de l'envoi de l'email de réinitialisation: {e}")


class PasswordResetConfirmView(generics.GenericAPIView):
    """
    Vue pour la confirmation de réinitialisation de mot de passe
    Utilise le token envoyé par email
    """
    
    serializer_class = PasswordResetConfirmSerializer
    permission_classes = [AllowAny]
    
    def post(self, request, *args, **kwargs):
        """Confirmation de réinitialisation de mot de passe"""
        
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            reset_token = serializer.validated_data['reset_token']
            user = reset_token.user
            
            # Changer le mot de passe
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            
            # Marquer le token comme utilisé
            reset_token.mark_as_used()
            
            # Supprimer tous les tokens existants
            Token.objects.filter(user=user).delete()
            
            return Response({
                'message': 'Mot de passe réinitialisé avec succès ! 🔐 Vous pouvez maintenant vous connecter.'
            }, status=status.HTTP_200_OK)
        
        return Response({
            'message': 'Erreur lors de la réinitialisation du mot de passe',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UserSessionsView(generics.ListAPIView):
    """
    Vue pour lister les sessions utilisateur
    Permet de suivre l'activité et la sécurité du compte
    """
    
    serializer_class = UserSessionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Récupère les sessions de l'utilisateur connecté"""
        return UserSession.objects.filter(user=self.request.user).order_by('-created_at')


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def verify_email_view(request):
    """
    Vue pour la vérification de l'email
    Marque l'email comme vérifié
    """
    
    try:
        user = request.user
        
        if user.is_verified:
            return Response({
                'message': 'Votre email est déjà vérifié ! ✅'
            }, status=status.HTTP_200_OK)
        
        # Marquer l'email comme vérifié
        user.is_verified = True
        user.save()
        
        # Ajouter des points bonus pour la vérification
        user.add_loyalty_points(50)
        
        return Response({
            'message': 'Email vérifié avec succès ! 🎉 +50 points de fidélité !',
            'loyalty_points': user.loyalty_points,
            'loyalty_level': user.loyalty_level
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'message': 'Erreur lors de la vérification de l\'email',
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def loyalty_stats_view(request):
    """
    Vue pour les statistiques de fidélité
    Affiche les points, le niveau et l'historique
    """
    
    try:
        user = request.user
        
        # Calculer les statistiques
        next_level_points = {
            'BRONZE': 1000,
            'SILVER': 5000,
            'GOLD': 10000,
            'DIAMOND': float('inf')
        }
        
        current_level_points = {
            'BRONZE': 0,
            'SILVER': 1000,
            'GOLD': 5000,
            'DIAMOND': 10000
        }
        
        points_to_next = next_level_points[user.loyalty_level] - user.loyalty_points
        progress_percentage = min(100, (user.loyalty_points - current_level_points[user.loyalty_level]) / 
                                (next_level_points[user.loyalty_level] - current_level_points[user.loyalty_level]) * 100)
        
        return Response({
            'loyalty_stats': {
                'current_points': user.loyalty_points,
                'current_level': user.loyalty_level,
                'points_to_next_level': points_to_next if points_to_next > 0 else 0,
                'progress_percentage': round(progress_percentage, 1),
                'next_level': 'SILVER' if user.loyalty_level == 'BRONZE' else
                             'GOLD' if user.loyalty_level == 'SILVER' else
                             'DIAMOND' if user.loyalty_level == 'GOLD' else 'MAX'
            }
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'message': 'Erreur lors de la récupération des statistiques',
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
