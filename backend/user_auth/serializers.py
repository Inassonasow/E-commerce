from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from .models import User, UserProfile, UserSession, PasswordResetToken


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour l'inscription d'un nouvel utilisateur
    Gère la validation et la création sécurisée du compte
    """
    
    # Champs de mot de passe avec confirmation
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password],
        style={'input_type': 'password'},
        help_text="Le mot de passe doit contenir au moins 8 caractères"
    )
    password_confirm = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        help_text="Confirmez votre mot de passe"
    )
    
    # Champs optionnels pour le profil
    phone = serializers.CharField(required=False, allow_blank=True)
    address = serializers.CharField(required=False, allow_blank=True)
    city = serializers.CharField(required=False, allow_blank=True)
    
    class Meta:
        model = User
        fields = [
            'username', 'email', 'first_name', 'last_name',
            'password', 'password_confirm', 'phone', 'address', 'city',
            'birth_date', 'gender', 'language', 'currency'
        ]
        extra_kwargs = {
            'username': {'help_text': 'Nom d\'utilisateur unique'},
            'email': {'help_text': 'Adresse email valide'},
            'first_name': {'help_text': 'Prénom'},
            'last_name': {'help_text': 'Nom de famille'},
            'birth_date': {'help_text': 'Date de naissance (YYYY-MM-DD)'},
            'gender': {'help_text': 'Genre (M/F/O)'},
            'language': {'help_text': 'Langue préférée (fr/en/wo)'},
            'currency': {'help_text': 'Devise préférée (FCFA/EUR/USD)'}
        }
    
    def validate(self, attrs):
        """Validation personnalisée des données d'inscription"""
        
        # Vérifier que les mots de passe correspondent
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({
                "password_confirm": "Les mots de passe ne correspondent pas."
            })
        
        # Vérifier que l'email n'est pas déjà utilisé
        if User.objects.filter(email=attrs['email']).exists():
            raise serializers.ValidationError({
                "email": "Cette adresse email est déjà utilisée."
            })
        
        # Vérifier que le nom d'utilisateur n'est pas déjà utilisé
        if User.objects.filter(username=attrs['username']).exists():
            raise serializers.ValidationError({
                "username": "Ce nom d'utilisateur est déjà utilisé."
            })
        
        return attrs
    
    def create(self, validated_data):
        """Création sécurisée de l'utilisateur"""
        
        # Supprimer le champ de confirmation du mot de passe
        validated_data.pop('password_confirm')
        
        # Créer l'utilisateur avec le mot de passe hashé
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            phone=validated_data.get('phone', ''),
            address=validated_data.get('address', ''),
            city=validated_data.get('city', ''),
            birth_date=validated_data.get('birth_date'),
            gender=validated_data.get('gender'),
            language=validated_data.get('language', 'fr'),
            currency=validated_data.get('currency', 'FCFA')
        )
        
        # Créer automatiquement le profil utilisateur
        UserProfile.objects.create(user=user)
        
        return user


class UserLoginSerializer(serializers.Serializer):
    """
    Sérialiseur pour la connexion utilisateur
    Valide les identifiants et retourne l'utilisateur authentifié
    """
    
    email = serializers.EmailField(
        help_text="Adresse email de votre compte"
    )
    password = serializers.CharField(
        style={'input_type': 'password'},
        help_text="Votre mot de passe"
    )
    
    def validate(self, attrs):
        """Validation des identifiants de connexion"""
        
        email = attrs.get('email')
        password = attrs.get('password')
        
        if email and password:
            # Authentifier l'utilisateur
            user = authenticate(
                request=self.context.get('request'),
                username=email,
                password=password
            )
            
            if not user:
                raise serializers.ValidationError(
                    "Impossible de se connecter avec les identifiants fournis."
                )
            
            if not user.is_active:
                raise serializers.ValidationError(
                    "Ce compte a été désactivé."
                )
            
            # Ajouter l'utilisateur aux attributs validés
            attrs['user'] = user
            
        else:
            raise serializers.ValidationError(
                "Veuillez fournir votre email et mot de passe."
            )
        
        return attrs


class UserProfileSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour le profil utilisateur
    Permet la lecture et la modification des informations du profil
    """
    
    # Champs calculés
    full_name = serializers.CharField(source='user.get_full_name', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    loyalty_level = serializers.CharField(source='user.loyalty_level', read_only=True)
    loyalty_points = serializers.IntegerField(source='user.loyalty_points', read_only=True)
    
    class Meta:
        model = UserProfile
        fields = [
            'id', 'full_name', 'email', 'company', 'job_title',
            'newsletter_subscription', 'sms_notifications', 'push_notifications',
            'favorite_categories', 'preferred_payment_method',
            'profile_public', 'show_purchase_history',
            'loyalty_level', 'loyalty_points',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def update(self, instance, validated_data):
        """Mise à jour du profil avec validation"""
        
        # Mettre à jour les champs du profil
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        instance.save()
        return instance


class UserDetailSerializer(serializers.ModelSerializer):
    """
    Sérialiseur détaillé pour l'utilisateur
    Inclut toutes les informations publiques et privées
    """
    
    # Profil étendu
    profile = UserProfileSerializer(read_only=True)
    
    # Informations de sécurité (lecture seule)
    is_verified = serializers.BooleanField(read_only=True)
    date_joined = serializers.DateTimeField(read_only=True)
    last_login = serializers.DateTimeField(read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'first_name', 'last_name',
            'phone', 'address', 'city', 'postal_code', 'country',
            'birth_date', 'gender', 'language', 'currency',
            'is_verified', 'date_joined', 'last_login',
            'loyalty_points', 'loyalty_level', 'profile'
        ]
        read_only_fields = [
            'id', 'email', 'is_verified', 'date_joined', 'last_login',
            'loyalty_points', 'loyalty_level'
        ]


class PasswordChangeSerializer(serializers.Serializer):
    """
    Sérialiseur pour le changement de mot de passe
    Requiert l'ancien mot de passe pour la sécurité
    """
    
    old_password = serializers.CharField(
        required=True,
        style={'input_type': 'password'},
        help_text="Votre mot de passe actuel"
    )
    new_password = serializers.CharField(
        required=True,
        validators=[validate_password],
        style={'input_type': 'password'},
        help_text="Nouveau mot de passe (min 8 caractères)"
    )
    new_password_confirm = serializers.CharField(
        required=True,
        style={'input_type': 'password'},
        help_text="Confirmez le nouveau mot de passe"
    )
    
    def validate(self, attrs):
        """Validation du changement de mot de passe"""
        
        # Vérifier que les nouveaux mots de passe correspondent
        if attrs['new_password'] != attrs['new_password_confirm']:
            raise serializers.ValidationError({
                "new_password_confirm": "Les nouveaux mots de passe ne correspondent pas."
            })
        
        # Vérifier l'ancien mot de passe
        user = self.context['request'].user
        if not user.check_password(attrs['old_password']):
            raise serializers.ValidationError({
                "old_password": "L'ancien mot de passe est incorrect."
            })
        
        return attrs


class PasswordResetRequestSerializer(serializers.Serializer):
    """
    Sérialiseur pour la demande de réinitialisation de mot de passe
    Envoie un email avec un token sécurisé
    """
    
    email = serializers.EmailField(
        help_text="Adresse email de votre compte"
    )
    
    def validate_email(self, value):
        """Vérifier que l'email existe"""
        if not User.objects.filter(email=value, is_active=True).exists():
            raise serializers.ValidationError(
                "Aucun compte actif trouvé avec cette adresse email."
            )
        return value


class PasswordResetConfirmSerializer(serializers.Serializer):
    """
    Sérialiseur pour la confirmation de réinitialisation de mot de passe
    Utilise le token envoyé par email
    """
    
    token = serializers.UUIDField(
        help_text="Token de réinitialisation reçu par email"
    )
    new_password = serializers.CharField(
        required=True,
        validators=[validate_password],
        style={'input_type': 'password'},
        help_text="Nouveau mot de passe (min 8 caractères)"
    )
    new_password_confirm = serializers.CharField(
        required=True,
        style={'input_type': 'password'},
        help_text="Confirmez le nouveau mot de passe"
    )
    
    def validate(self, attrs):
        """Validation de la réinitialisation de mot de passe"""
        
        # Vérifier que les mots de passe correspondent
        if attrs['new_password'] != attrs['new_password_confirm']:
            raise serializers.ValidationError({
                "new_password_confirm": "Les mots de passe ne correspondent pas."
            })
        
        # Vérifier que le token est valide
        try:
            reset_token = PasswordResetToken.objects.get(
                token=attrs['token'],
                is_used=False
            )
            
            if reset_token.is_expired():
                raise serializers.ValidationError({
                    "token": "Ce token de réinitialisation a expiré."
                })
            
            attrs['reset_token'] = reset_token
            
        except PasswordResetToken.DoesNotExist:
            raise serializers.ValidationError({
                "token": "Token de réinitialisation invalide."
            })
        
        return attrs


class UserSessionSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour les sessions utilisateur
    Utilisé pour le suivi de sécurité et l'analytics
    """
    
    # Informations de l'utilisateur
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)
    
    # Durée de session calculée
    session_duration = serializers.SerializerMethodField()
    
    class Meta:
        model = UserSession
        fields = [
            'id', 'username', 'email', 'session_key',
            'ip_address', 'user_agent', 'device_type',
            'country', 'city', 'created_at', 'last_activity',
            'is_active', 'session_duration'
        ]
        read_only_fields = ['id', 'created_at', 'last_activity']
    
    def get_session_duration(self, obj):
        """Calcule et formate la durée de session"""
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






