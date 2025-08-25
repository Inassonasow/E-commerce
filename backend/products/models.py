from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import Avg
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nom")
    description = models.TextField(blank=True, verbose_name="Description")
    image = models.URLField(max_length=500, blank=True, null=True, verbose_name="Image URL")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Nom")
    description = models.TextField(verbose_name="Description")
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        verbose_name="Prix",
        validators=[MinValueValidator(0.01)]
    )
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL,  # Temporairement SET_NULL pour la migration
        related_name='products',
        verbose_name="Catégorie",
        null=True,  # Temporairement nullable
        blank=True  # Temporairement optionnel
    )
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock disponible")
    image = models.URLField(max_length=500, blank=True, null=True, verbose_name="Image URL")
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    rating = models.DecimalField(
        max_digits=3, 
        decimal_places=2, 
        default=0.00,
        validators=[MinValueValidator(0.00), MaxValueValidator(5.00)],
        verbose_name="Note moyenne"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['-created_at']

    def __str__(self):
        return self.name
    
    def is_in_stock(self):
        return self.stock > 0


class Review(models.Model):
    """
    Modèle pour les avis et notations des produits
    Permet aux utilisateurs de noter et commenter les produits
    """
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews', verbose_name="Produit")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Utilisateur")
    
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        validators=[MinValueValidator(0.00), MaxValueValidator(5.00)],
        verbose_name="Note"
    )
    
    comment = models.TextField(verbose_name="Commentaire")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Dernière modification")

    class Meta:
        verbose_name = "Avis"
        verbose_name_plural = "Avis"
        unique_together = ['product', 'user']  # Un seul avis par utilisateur par produit
        ordering = ['-created_at']

    def __str__(self):
        return f"Avis de {self.user.username} sur {self.product.name} - {self.rating}/5"

    def save(self, *args, **kwargs):
        """Met à jour automatiquement la note moyenne du produit"""
        super().save(*args, **kwargs)
        
        # Recalculer la note moyenne du produit
        avg_rating = self.product.reviews.aggregate(Avg('rating'))['rating__avg']
        if avg_rating:
            self.product.rating = round(avg_rating, 2)
            self.product.save()


