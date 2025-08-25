from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.utils import timezone
from datetime import timedelta
import uuid

class User(AbstractUser):
    """
    Modèle utilisateur personnalisé étendant AbstractUser de Django
    Ajoute des champs supplémentaires pour un profil e-commerce complet
    """
    
    # Identifiants uniques
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Informations de base
    email = models.EmailField(unique=True, verbose_name="Adresse email")
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Le numéro de téléphone doit être au format: '+999999999'. Jusqu'à 15 chiffres autorisés."
    )
    phone = models.CharField(validators=[phone_regex], max_length=17, blank=True, verbose_name="Téléphone")
    
    # Informations personnelles
    birth_date = models.DateField(null=True, blank=True, verbose_name="Date de naissance")
    gender = models.CharField(
        max_length=10,
        choices=[
            ('M', 'Masculin'),
            ('F', 'Féminin'),
            ('O', 'Autre'),
        ],
        blank=True,
        verbose_name="Genre"
    )
    
    # Adresse de livraison
    address = models.TextField(blank=True, verbose_name="Adresse complète")
    city = models.CharField(max_length=100, blank=True, verbose_name="Ville")
    postal_code = models.CharField(max_length=10, blank=True, verbose_name="Code postal")
    country = models.CharField(max_length=100, default="Sénégal", verbose_name="Pays")
    
    # Préférences utilisateur
    language = models.CharField(
        max_length=10,
        choices=[
            ('fr', 'Français'),
            ('en', 'English'),
            ('wo', 'Wolof'),
        ],
        default='fr',
        verbose_name="Langue préférée"
    )
    
    currency = models.CharField(
        max_length=10,  # Augmenté de 3 à 10 pour accommoder "FCFA"
        choices=[
            ('FCFA', 'Franc CFA'),
            ('EUR', 'Euro'),
            ('USD', 'Dollar US'),
        ],
        default='FCFA',
        verbose_name="Devise préférée"
    )
    
    # Paramètres de compte
    is_verified = models.BooleanField(default=False, verbose_name="Email vérifié")
    email_verification_token = models.UUIDField(default=uuid.uuid4, editable=False)
    email_verification_expires = models.DateTimeField(default=timezone.now)
    
    # Programme de fidélité
    loyalty_points = models.PositiveIntegerField(default=0, verbose_name="Points de fidélité")
    loyalty_level = models.CharField(
        max_length=20,
        choices=[
            ('BRONZE', 'Bronze'),
            ('SILVER', 'Argent'),
            ('GOLD', 'Or'),
            ('DIAMOND', 'Diamant'),
        ],
        default='BRONZE',
        verbose_name="Niveau de fidélité"
    )
    
    # Métadonnées
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")
    last_login_ip = models.GenericIPAddressField(null=True, blank=True, verbose_name="Dernière IP de connexion")
    
    # Champs requis pour l'authentification
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
        ordering = ['-date_joined']
    
    def __str__(self):
        """Représentation string de l'utilisateur"""
        return f"{self.email} ({self.username})"
    
    def get_full_name(self):
        """Retourne le nom complet de l'utilisateur"""
        return f"{self.first_name} {self.last_name}".strip() or self.username
    
    def calculate_loyalty_level(self):
        """Calcule automatiquement le niveau de fidélité basé sur les points"""
        if self.loyalty_points >= 10000:
            self.loyalty_level = 'DIAMOND'
        elif self.loyalty_points >= 5000:
            self.loyalty_level = 'GOLD'
        elif self.loyalty_points >= 1000:
            self.loyalty_level = 'SILVER'
        else:
            self.loyalty_level = 'BRONZE'
        self.save()
    
    def add_loyalty_points(self, points):
        """Ajoute des points de fidélité et met à jour le niveau"""
        self.loyalty_points += points
        self.calculate_loyalty_level()
    
    def is_email_verification_expired(self):
        """Vérifie si le token de vérification email a expiré (24h)"""
        return timezone.now() > self.email_verification_expires
    
    def generate_new_verification_token(self):
        """Génère un nouveau token de vérification email"""
        self.email_verification_token = uuid.uuid4()
        self.email_verification_expires = timezone.now() + timedelta(hours=24)
        self.save()


class UserProfile(models.Model):
    """
    Profil étendu pour informations supplémentaires
    Séparé du modèle User pour une meilleure organisation
    """
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name="Utilisateur")
    
    # Informations professionnelles
    company = models.CharField(max_length=100, blank=True, verbose_name="Entreprise")
    job_title = models.CharField(max_length=100, blank=True, verbose_name="Poste")
    
    # Préférences de communication
    newsletter_subscription = models.BooleanField(default=True, verbose_name="Abonnement newsletter")
    sms_notifications = models.BooleanField(default=True, verbose_name="Notifications SMS")
    push_notifications = models.BooleanField(default=True, verbose_name="Notifications push")
    
    # Préférences de shopping
    favorite_categories = models.ManyToManyField(
        'products.Category',
        blank=True,
        verbose_name="Catégories préférées"
    )
    preferred_payment_method = models.CharField(
        max_length=20,
        choices=[
            ('CARD', 'Carte bancaire'),
            ('ORANGE_MONEY', 'Orange Money'),
            ('WAVE', 'Wave'),
            ('FREE_MONEY', 'Free Money'),
            ('CASH', 'Espèces'),
        ],
        default='CARD',
        verbose_name="Méthode de paiement préférée"
    )
    
    # Paramètres de confidentialité
    profile_public = models.BooleanField(default=False, verbose_name="Profil public")
    show_purchase_history = models.BooleanField(default=False, verbose_name="Afficher l'historique d'achat")
    
    # Métadonnées
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")
    
    class Meta:
        verbose_name = "Profil utilisateur"
        verbose_name_plural = "Profils utilisateurs"
    
    def __str__(self):
        """Représentation string du profil"""
        return f"Profil de {self.user.username}"
    
    def get_preferences_summary(self):
        """Retourne un résumé des préférences utilisateur"""
        return {
            'newsletter': self.newsletter_subscription,
            'sms': self.sms_notifications,
            'push': self.push_notifications,
            'payment_method': self.preferred_payment_method,
            'public_profile': self.profile_public
        }


class UserSession(models.Model):
    """
    Suivi des sessions utilisateur pour la sécurité et l'analytics
    """
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions', verbose_name="Utilisateur")
    session_key = models.CharField(max_length=40, verbose_name="Clé de session")
    
    # Informations de connexion
    ip_address = models.GenericIPAddressField(verbose_name="Adresse IP")
    user_agent = models.TextField(verbose_name="User Agent")
    device_type = models.CharField(
        max_length=20,
        choices=[
            ('DESKTOP', 'Ordinateur'),
            ('MOBILE', 'Mobile'),
            ('TABLET', 'Tablette'),
        ],
        verbose_name="Type d'appareil"
    )
    
    # Géolocalisation
    country = models.CharField(max_length=100, blank=True, verbose_name="Pays")
    city = models.CharField(max_length=100, blank=True, verbose_name="Ville")
    
    # Métadonnées
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Début de session")
    last_activity = models.DateTimeField(auto_now=True, verbose_name="Dernière activité")
    is_active = models.BooleanField(default=True, verbose_name="Session active")
    
    class Meta:
        verbose_name = "Session utilisateur"
        verbose_name_plural = "Sessions utilisateurs"
        ordering = ['-created_at']
    
    def __str__(self):
        """Représentation string de la session"""
        return f"Session {self.session_key} - {self.user.username}"
    
    def get_session_duration(self):
        """Calcule la durée de la session"""
        if self.is_active:
            return timezone.now() - self.created_at
        return self.last_activity - self.created_at


class PasswordResetToken(models.Model):
    """
    Tokens pour la réinitialisation de mot de passe
    Sécurisé avec expiration automatique
    """
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='password_reset_tokens', verbose_name="Utilisateur")
    token = models.UUIDField(default=uuid.uuid4, editable=False, verbose_name="Token de réinitialisation")
    
    # Sécurité
    is_used = models.BooleanField(default=False, verbose_name="Token utilisé")
    expires_at = models.DateTimeField(verbose_name="Expire le")
    
    # Métadonnées
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    used_at = models.DateTimeField(null=True, blank=True, verbose_name="Date d'utilisation")
    
    class Meta:
        verbose_name = "Token de réinitialisation"
        verbose_name_plural = "Tokens de réinitialisation"
        ordering = ['-created_at']
    
    def __str__(self):
        """Représentation string du token"""
        return f"Token reset pour {self.user.username}"
    
    def is_expired(self):
        """Vérifie si le token a expiré"""
        return timezone.now() > self.expires_at
    
    def is_valid(self):
        """Vérifie si le token est valide (non expiré et non utilisé)"""
        return not self.is_used and not self.is_expired()
    
    def mark_as_used(self):
        """Marque le token comme utilisé"""
        self.is_used = True
        self.used_at = timezone.now()
        self.save()
