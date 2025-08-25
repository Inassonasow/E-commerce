from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from products.models import Product


class Cart(models.Model):
    """
    Modèle pour le panier d'achat de l'utilisateur
    Gère les produits ajoutés et calcule les totaux
    """
    
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Utilisateur")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")

    class Meta:
        verbose_name = "Panier"
        verbose_name_plural = "Paniers"

    def __str__(self):
        return f"Panier de {self.user.username}"

    @property
    def total_items(self):
        """Calcule le nombre total d'articles dans le panier"""
        return sum(item.quantity for item in self.items.all())

    @property
    def total_price(self):
        """Calcule le prix total du panier"""
        return sum(item.total_price for item in self.items.all())


class CartItem(models.Model):
    """
    Modèle pour les éléments individuels du panier
    Lie un produit à une quantité dans le panier
    """
    
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items', verbose_name="Panier")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Produit")
    quantity = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        verbose_name="Quantité"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'ajout")

    class Meta:
        verbose_name = "Élément du panier"
        verbose_name_plural = "Éléments du panier"
        unique_together = ['cart', 'product']

    def __str__(self):
        return f"{self.quantity}x {self.product.name} dans {self.cart}"

    @property
    def total_price(self):
        """Calcule le prix total de cet élément (prix × quantité)"""
        return self.product.price * self.quantity


class Order(models.Model):
    """
    Modèle pour les commandes des utilisateurs
    Gère le processus de commande complet
    """
    
    STATUS_CHOICES = [
        ('PENDING', 'En attente'),
        ('CONFIRMED', 'Confirmée'),
        ('SHIPPED', 'Expédiée'),
        ('DELIVERED', 'Livrée'),
        ('CANCELLED', 'Annulée'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('CARD', 'Carte bancaire'),
        ('ORANGE_MONEY', 'Orange Money'),
        ('WAVE', 'Wave'),
        ('FREE_MONEY', 'Free Money'),
        ('CASH', 'Espèces'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Utilisateur")
    order_number = models.CharField(max_length=50, unique=True, verbose_name="Numéro de commande")
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING',
        verbose_name="Statut"
    )
    
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Montant total"
    )
    
    shipping_address = models.TextField(verbose_name="Adresse de livraison")
    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        default='CARD',
        verbose_name="Méthode de paiement"
    )
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")

    class Meta:
        verbose_name = "Commande"
        verbose_name_plural = "Commandes"
        ordering = ['-created_at']

    def __str__(self):
        return f"Commande {self.order_number} - {self.user.username}"

    def save(self, *args, **kwargs):
        """Génère automatiquement le numéro de commande si nécessaire"""
        if not self.order_number:
            import uuid
            self.order_number = f"ORD-{self.created_at.strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)


class OrderItem(models.Model):
    """
    Modèle pour les éléments individuels d'une commande
    Conserve le prix au moment de la commande
    """
    
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name="Commande")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Produit")
    quantity = models.PositiveIntegerField(verbose_name="Quantité")
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Prix unitaire"
    )

    class Meta:
        verbose_name = "Élément de commande"
        verbose_name_plural = "Éléments de commande"

    def __str__(self):
        return f"{self.quantity}x {self.product.name} dans {self.order}"

    @property
    def total_price(self):
        """Calcule le prix total de cet élément de commande"""
        return self.price * self.quantity
