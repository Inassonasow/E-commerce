from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import User, UserProfile, UserSession, PasswordResetToken


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Interface d'administration personnalisée pour le modèle User
    Étend UserAdmin de Django avec des fonctionnalités supplémentaires
    """
    
    # Champs à afficher dans la liste des utilisateurs
    list_display = [
        'username', 'email', 'full_name', 'loyalty_level', 'loyalty_points',
        'is_verified', 'is_active', 'date_joined', 'last_login'
    ]
    
    # Filtres pour la recherche et le tri
    list_filter = [
        'loyalty_level', 'is_verified', 'is_active', 'is_staff', 'is_superuser',
        'language', 'currency', 'gender', 'date_joined', 'last_login'
    ]
    
    # Champs de recherche
    search_fields = ['username', 'email', 'first_name', 'last_name', 'phone']
    
    # Tri par défaut
    ordering = ['-date_joined']
    
    # Champs en lecture seule
    readonly_fields = [
        'id', 'loyalty_points', 'loyalty_level', 'date_joined', 'last_login',
        'last_login_ip', 'created_at', 'updated_at'
    ]
    
    # Groupes de champs dans le formulaire d'édition
    fieldsets = (
        # Informations de base
        ('Informations de base', {
            'fields': ('username', 'email', 'password')
        }),
        
        # Informations personnelles
        ('Informations personnelles', {
            'fields': ('first_name', 'last_name', 'birth_date', 'gender')
        }),
        
        # Contact et adresse
        ('Contact et adresse', {
            'fields': ('phone', 'address', 'city', 'postal_code', 'country')
        }),
        
        # Préférences
        ('Préférences', {
            'fields': ('language', 'currency')
        }),
        
        # Programme de fidélité
        ('Programme de fidélité', {
            'fields': ('loyalty_points', 'loyalty_level'),
            'classes': ('collapse',)
        }),
        
        # Sécurité
        ('Sécurité', {
            'fields': ('is_verified', 'email_verification_token', 'email_verification_expires'),
            'classes': ('collapse',)
        }),
        
        # Permissions
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        
        # Dates importantes
        ('Dates importantes', {
            'fields': ('date_joined', 'last_login', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    # Champs pour l'ajout d'un nouvel utilisateur
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2'),
        }),
    )
    
    # Actions personnalisées
    actions = [
        'verify_users', 'add_loyalty_points', 'reset_loyalty_points',
        'activate_users', 'deactivate_users'
    ]
    
    def full_name(self, obj):
        """Affiche le nom complet de l'utilisateur"""
        return obj.get_full_name()
    full_name.short_description = 'Nom complet'
    
    def loyalty_level_display(self, obj):
        """Affiche le niveau de fidélité avec couleur"""
        colors = {
            'BRONZE': '#cd7f32',
            'SILVER': '#c0c0c0',
            'GOLD': '#ffd700',
            'DIAMOND': '#b9f2ff'
        }
        color = colors.get(obj.loyalty_level, '#000000')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color,
            obj.loyalty_level
        )
    loyalty_level_display.short_description = 'Niveau de fidélité'
    
    def verify_users(self, request, queryset):
        """Action pour vérifier les emails des utilisateurs sélectionnés"""
        updated = queryset.update(is_verified=True)
        self.message_user(
            request,
            f'{updated} utilisateur(s) marqué(s) comme vérifié(s) ! ✅'
        )
    verify_users.short_description = "Marquer comme vérifié"
    
    def add_loyalty_points(self, request, queryset):
        """Action pour ajouter des points de fidélité"""
        # Cette action nécessiterait une interface plus complexe
        # Pour l'instant, on ajoute 100 points à tous
        for user in queryset:
            user.add_loyalty_points(100)
        self.message_user(
            request,
            f'+100 points de fidélité ajoutés à {queryset.count()} utilisateur(s) ! 🎁'
        )
    add_loyalty_points.short_description = "Ajouter 100 points de fidélité"
    
    def reset_loyalty_points(self, request, queryset):
        """Action pour remettre à zéro les points de fidélité"""
        updated = queryset.update(loyalty_points=0, loyalty_level='BRONZE')
        self.message_user(
            request,
            f'Points de fidélité remis à zéro pour {updated} utilisateur(s) ! 🔄'
        )
    reset_loyalty_points.short_description = "Remettre à zéro les points de fidélité"
    
    def activate_users(self, request, queryset):
        """Action pour activer les utilisateurs"""
        updated = queryset.update(is_active=True)
        self.message_user(
            request,
            f'{updated} utilisateur(s) activé(s) ! ✅'
        )
    activate_users.short_description = "Activer les utilisateurs"
    
    def deactivate_users(self, request, queryset):
        """Action pour désactiver les utilisateurs"""
        updated = queryset.update(is_active=False)
        self.message_user(
            request,
            f'{updated} utilisateur(s) désactivé(s) ! ❌'
        )
    deactivate_users.short_description = "Désactiver les utilisateurs"


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour le modèle UserProfile
    Gère les informations étendues des utilisateurs
    """
    
    list_display = [
        'user', 'company', 'job_title', 'newsletter_subscription',
        'sms_notifications', 'push_notifications', 'preferred_payment_method'
    ]
    
    list_filter = [
        'newsletter_subscription', 'sms_notifications', 'push_notifications',
        'preferred_payment_method', 'profile_public', 'show_purchase_history'
    ]
    
    search_fields = ['user__username', 'user__email', 'company', 'job_title']
    
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Utilisateur', {
            'fields': ('user',)
        }),
        ('Informations professionnelles', {
            'fields': ('company', 'job_title')
        }),
        ('Préférences de communication', {
            'fields': ('newsletter_subscription', 'sms_notifications', 'push_notifications')
        }),
        ('Préférences de shopping', {
            'fields': ('favorite_categories', 'preferred_payment_method')
        }),
        ('Paramètres de confidentialité', {
            'fields': ('profile_public', 'show_purchase_history')
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    filter_horizontal = ['favorite_categories']


@admin.register(UserSession)
class UserSessionAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour le modèle UserSession
    Suivi des sessions utilisateur pour la sécurité
    """
    
    list_display = [
        'user', 'ip_address', 'device_type', 'country', 'city',
        'created_at', 'last_activity', 'is_active', 'session_duration'
    ]
    
    list_filter = [
        'device_type', 'is_active', 'country', 'created_at'
    ]
    
    search_fields = ['user__username', 'user__email', 'ip_address', 'session_key']
    
    readonly_fields = [
        'user', 'session_key', 'ip_address', 'user_agent', 'device_type',
        'country', 'city', 'created_at', 'last_activity'
    ]
    
    fieldsets = (
        ('Utilisateur', {
            'fields': ('user',)
        }),
        ('Informations de session', {
            'fields': ('session_key', 'is_active')
        }),
        ('Informations techniques', {
            'fields': ('ip_address', 'user_agent', 'device_type')
        }),
        ('Géolocalisation', {
            'fields': ('country', 'city')
        }),
        ('Horodatage', {
            'fields': ('created_at', 'last_activity')
        }),
    )
    
    def session_duration(self, obj):
        """Affiche la durée de session formatée"""
        duration = obj.get_session_duration()
        total_seconds = int(duration.total_seconds())
        
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        if hours > 0:
            return f"{hours}h {minutes}m {seconds}s"
        elif minutes > 0:
            return f"{minutes}m {seconds}s"
        else:
            return f"{seconds}s"
    session_duration.short_description = 'Durée de session'
    
    # Désactiver la création et modification manuelles
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False


@admin.register(PasswordResetToken)
class PasswordResetTokenAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour le modèle PasswordResetToken
    Gestion des tokens de réinitialisation de mot de passe
    """
    
    list_display = [
        'user', 'token', 'is_used', 'created_at', 'expires_at', 'used_at', 'is_valid'
    ]
    
    list_filter = ['is_used', 'created_at', 'expires_at']
    
    search_fields = ['user__username', 'user__email', 'token']
    
    readonly_fields = [
        'user', 'token', 'created_at', 'expires_at', 'used_at'
    ]
    
    fieldsets = (
        ('Utilisateur', {
            'fields': ('user',)
        }),
        ('Token', {
            'fields': ('token',)
        }),
        ('Statut', {
            'fields': ('is_used',)
        }),
        ('Horodatage', {
            'fields': ('created_at', 'expires_at', 'used_at')
        }),
    )
    
    def is_valid(self, obj):
        """Affiche si le token est encore valide"""
        if obj.is_valid():
            return format_html(
                '<span style="color: green; font-weight: bold;">✅ Valide</span>'
            )
        else:
            return format_html(
                '<span style="color: red; font-weight: bold;">❌ Expiré/Utilisé</span>'
            )
    is_valid.short_description = 'Statut du token'
    
    # Désactiver la création et modification manuelles
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False


# Configuration de l'interface d'administration
admin.site.site_header = "Administration E-commerce 🛒"
admin.site.site_title = "E-commerce Admin"
admin.site.index_title = "Bienvenue dans l'administration de votre plateforme e-commerce ! 🚀"
