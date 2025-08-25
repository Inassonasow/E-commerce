from rest_framework import serializers
from .models import Cart, CartItem, Order, OrderItem
from products.serializers import ProductSerializer


class CartItemSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour les éléments du panier
    Inclut les informations du produit et calcule le prix total
    """
    
    # Informations du produit (lecture seule)
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_image = serializers.URLField(source='product.image', read_only=True)
    product_price = serializers.DecimalField(source='product.price', max_digits=10, decimal_places=2, read_only=True)
    
    # Prix total calculé pour cet élément
    total_price = serializers.SerializerMethodField()
    
    class Meta:
        model = CartItem
        fields = [
            'id', 'product', 'product_name', 'product_image', 'product_price',
            'quantity', 'total_price', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
    
    def get_total_price(self, obj):
        """Calcule le prix total de l'élément (prix × quantité)"""
        return obj.total_price
    
    def validate_quantity(self, value):
        """Valide que la quantité est positive"""
        if value <= 0:
            raise serializers.ValidationError("La quantité doit être supérieure à 0.")
        return value
    
    def validate(self, attrs):
        """Validation personnalisée des données"""
        
        # Vérifier que le produit est actif
        product = attrs.get('product')
        if product and not product.is_active:
            raise serializers.ValidationError({
                "product": "Ce produit n'est plus disponible."
            })
        
        # Vérifier le stock disponible
        if product and 'quantity' in attrs:
            if attrs['quantity'] > product.stock:
                raise serializers.ValidationError({
                    "quantity": f"Stock insuffisant. Disponible: {product.stock}"
                })
        
        return attrs


class CartSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour le panier complet
    Inclut tous les éléments et calcule les totaux
    """
    
    # Éléments du panier avec détails
    items = CartItemSerializer(many=True, read_only=True)
    
    # Totaux calculés
    total_items = serializers.IntegerField(read_only=True)
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = Cart
        fields = [
            'id', 'user', 'items', 'total_items', 'total_price',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']


class OrderItemSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour les éléments d'une commande
    Inclut les informations du produit et le prix au moment de la commande
    """
    
    # Informations du produit
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_image = serializers.URLField(source='product.image', read_only=True)
    
    # Prix total calculé
    total_price = serializers.SerializerMethodField()
    
    class Meta:
        model = OrderItem
        fields = [
            'id', 'order', 'product', 'product_name', 'product_image',
            'quantity', 'price', 'total_price'
        ]
        read_only_fields = ['id', 'order', 'price']
    
    def get_total_price(self, obj):
        """Calcule le prix total de l'élément de commande"""
        return obj.total_price


class OrderSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour les commandes
    Inclut tous les éléments et informations de la commande
    """
    
    # Éléments de la commande
    items = OrderItemSerializer(many=True, read_only=True)
    
    # Informations utilisateur
    user_email = serializers.EmailField(source='user.email', read_only=True)
    user_full_name = serializers.CharField(source='user.get_full_name', read_only=True)
    
    # Statut lisible
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    # Totaux calculés
    total_items = serializers.SerializerMethodField()
    
    class Meta:
        model = Order
        fields = [
            'id', 'user', 'user_email', 'user_full_name', 'order_number',
            'status', 'status_display', 'total_amount', 'shipping_address',
            'payment_method', 'items', 'total_items', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'user', 'order_number', 'total_amount', 'created_at', 'updated_at'
        ]
    
    def get_total_items(self, obj):
        """Calcule le nombre total d'articles dans la commande"""
        return sum(item.quantity for item in obj.items.all())
    
    def validate_shipping_address(self, value):
        """Valide l'adresse de livraison"""
        if not value or len(value.strip()) < 10:
            raise serializers.ValidationError(
                "L'adresse de livraison doit contenir au moins 10 caractères."
            )
        return value
    
    def validate_payment_method(self, value):
        """Valide la méthode de paiement"""
        valid_methods = ['CARD', 'ORANGE_MONEY', 'WAVE', 'FREE_MONEY', 'CASH']
        if value not in valid_methods:
            raise serializers.ValidationError({
                "payment_method": f"Méthode de paiement invalide. Méthodes acceptées: {', '.join(valid_methods)}"
            })
        return value


class CreateOrderSerializer(serializers.Serializer):
    """
    Sérialiseur pour la création d'une commande
    Valide les données nécessaires à la création
    """
    
    shipping_address = serializers.CharField(
        required=True,
        max_length=500,
        help_text="Adresse complète de livraison"
    )
    
    payment_method = serializers.ChoiceField(
        choices=[
            ('CARD', 'Carte bancaire'),
            ('ORANGE_MONEY', 'Orange Money'),
            ('WAVE', 'Wave'),
            ('FREE_MONEY', 'Free Money'),
            ('CASH', 'Espèces')
        ],
        default='CARD',
        help_text="Méthode de paiement préférée"
    )
    
    # Champs optionnels
    special_instructions = serializers.CharField(
        required=False,
        max_length=500,
        help_text="Instructions spéciales pour la livraison"
    )
    
    def validate_shipping_address(self, value):
        """Valide l'adresse de livraison"""
        if not value or len(value.strip()) < 10:
            raise serializers.ValidationError(
                "L'adresse de livraison doit contenir au moins 10 caractères."
            )
        return value


class UpdateOrderStatusSerializer(serializers.Serializer):
    """
    Sérialiseur pour la mise à jour du statut d'une commande
    Permet aux administrateurs de modifier le statut
    """
    
    status = serializers.ChoiceField(
        choices=[
            ('PENDING', 'En attente'),
            ('CONFIRMED', 'Confirmée'),
            ('SHIPPED', 'Expédiée'),
            ('DELIVERED', 'Livrée'),
            ('CANCELLED', 'Annulée')
        ],
        help_text="Nouveau statut de la commande"
    )
    
    # Champs optionnels pour le suivi
    tracking_number = serializers.CharField(
        required=False,
        max_length=100,
        help_text="Numéro de suivi de livraison"
    )
    
    estimated_delivery = serializers.DateField(
        required=False,
        help_text="Date de livraison estimée (YYYY-MM-DD)"
    )
    
    notes = serializers.CharField(
        required=False,
        max_length=500,
        help_text="Notes additionnelles sur le statut"
    )


class CartSummarySerializer(serializers.Serializer):
    """
    Sérialiseur pour un résumé du panier
    Utilisé pour afficher les informations essentielles
    """
    
    total_items = serializers.IntegerField()
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    items_count = serializers.IntegerField()
    
    # Informations sur les produits
    products_summary = serializers.ListField(
        child=serializers.DictField()
    )
    
    # Validation du panier
    is_valid = serializers.BooleanField()
    validation_errors = serializers.ListField(
        child=serializers.CharField(),
        required=False
    )






