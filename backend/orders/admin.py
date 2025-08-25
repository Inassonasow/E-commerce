from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Sum, Count
from .models import Cart, CartItem, Order, OrderItem


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour le modèle Cart
    Gère l'affichage et la gestion des paniers utilisateurs
    """
    
    list_display = [
        'user', 'total_items', 'total_price', 'created_at', 'updated_at'
    ]
    
    list_filter = ['created_at', 'updated_at']
    
    search_fields = ['user__username', 'user__email']
    
    readonly_fields = ['total_items', 'total_price', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Utilisateur', {
            'fields': ('user',)
        }),
        ('Informations du panier', {
            'fields': ('total_items', 'total_price'),
            'classes': ('collapse',)
        }),
        ('Horodatage', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def total_items(self, obj):
        """Affiche le nombre total d'articles dans le panier"""
        return obj.total_items
    total_items.short_description = 'Articles'
    
    def total_price(self, obj):
        """Affiche le prix total du panier avec formatage"""
        return f"{obj.total_price:.2f} €"
    total_price.short_description = 'Prix total'
    
    # Désactiver la création manuelle
    def has_add_permission(self, request):
        return False


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour le modèle CartItem
    Gère les éléments individuels des paniers
    """
    
    list_display = [
        'cart', 'product', 'quantity', 'total_price'
    ]
    
    list_filter = ['product__category']
    
    search_fields = [
        'cart__user__username', 'cart__user__email', 'product__name'
    ]
    
    readonly_fields = ['total_price']
    
    fieldsets = (
        ('Panier', {
            'fields': ('cart',)
        }),
        ('Produit', {
            'fields': ('product', 'quantity')
        }),
        ('Calculs', {
            'fields': ('total_price',),
            'classes': ('collapse',)
        }),
    )
    
    def total_price(self, obj):
        """Affiche le prix total de l'élément avec formatage"""
        return f"{obj.total_price:.2f} €"
    total_price.short_description = 'Prix total'
    
    # Désactiver la création manuelle
    def has_add_permission(self, request):
        return False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour le modèle Order
    Gère les commandes avec actions personnalisées
    """
    
    list_display = [
        'order_number', 'user', 'status', 'total_amount', 'total_items',
        'created_at'
    ]
    
    list_filter = [
        'status', 'created_at', 'updated_at'
    ]
    
    search_fields = [
        'order_number', 'user__username', 'user__email', 'shipping_address'
    ]
    
    readonly_fields = [
        'order_number', 'total_amount', 'created_at', 'updated_at'
    ]
    
    fieldsets = (
        ('Informations de base', {
            'fields': ('order_number', 'user', 'status')
        }),
        ('Détails de la commande', {
            'fields': ('total_amount', 'shipping_address', 'payment_method')
        }),
        ('Horodatage', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    # Actions personnalisées
    actions = [
        'mark_as_confirmed', 'mark_as_shipped', 'mark_as_delivered',
        'mark_as_cancelled', 'export_orders'
    ]
    
    def total_items(self, obj):
        """Affiche le nombre total d'articles dans la commande"""
        return obj.items.aggregate(total=Sum('quantity'))['total'] or 0
    total_items.short_description = 'Articles'
    
    def mark_as_confirmed(self, request, queryset):
        """Marque les commandes sélectionnées comme confirmées"""
        updated = queryset.update(status='CONFIRMED')
        self.message_user(
            request,
            f'{updated} commande(s) marquée(s) comme confirmée(s) ! ✅'
        )
    mark_as_confirmed.short_description = "Marquer comme confirmées"
    
    def mark_as_shipped(self, request, queryset):
        """Marque les commandes sélectionnées comme expédiées"""
        updated = queryset.update(status='SHIPPED')
        self.message_user(
            request,
            f'{updated} commande(s) marquée(s) comme expédiée(s) ! 🚚'
        )
    mark_as_shipped.short_description = "Marquer comme expédiées"
    
    def mark_as_delivered(self, request, queryset):
        """Marque les commandes sélectionnées comme livrées"""
        updated = queryset.update(status='DELIVERED')
        self.message_user(
            request,
            f'{updated} commande(s) marquée(s) comme livrée(s) ! 📦'
        )
    mark_as_delivered.short_description = "Marquer comme livrées"
    
    def mark_as_cancelled(self, request, queryset):
        """Marque les commandes sélectionnées comme annulées"""
        updated = queryset.update(status='CANCELLED')
        self.message_user(
            request,
            f'{updated} commande(s) marquée(s) comme annulée(s) ! ❌'
        )
    mark_as_cancelled.short_description = "Marquer comme annulées"
    
    def export_orders(self, request, queryset):
        """Exporte les commandes sélectionnées (fonctionnalité à implémenter)"""
        self.message_user(
            request,
            f'Fonctionnalité d\'export à implémenter pour {queryset.count()} commande(s) 📊'
        )
    export_orders.short_description = "Exporter les commandes"


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """
    Interface d'administration pour le modèle OrderItem
    Gère les éléments individuels des commandes
    """
    
    list_display = [
        'order', 'product', 'quantity', 'total_price'
    ]
    
    list_filter = ['order__status', 'product__category']
    
    search_fields = [
        'order__order_number', 'product__name', 'order__user__username'
    ]
    
    readonly_fields = ['total_price']
    
    fieldsets = (
        ('Commande', {
            'fields': ('order',)
        }),
        ('Produit', {
            'fields': ('product', 'quantity')
        }),
        ('Calculs', {
            'fields': ('total_price',),
            'classes': ('collapse',)
        }),
    )
    
    def total_price(self, obj):
        """Affiche le prix total de l'élément avec formatage"""
        return f"{obj.total_price:.2f} €"
    total_price.short_description = 'Prix total'
    
    # Désactiver la création et modification manuelles
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False


# Configuration de l'interface d'administration
admin.site.site_header = "Administration E-commerce 🛒"
admin.site.site_title = "E-commerce Admin"
admin.site.index_title = "Bienvenue dans l'administration de votre plateforme e-commerce ! 🚀"
