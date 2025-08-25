from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    # === GESTION DU PANIER ===
    
    # Afficher le contenu du panier
    path('cart/', views.CartView.as_view(), name='cart'),
    
    # Ajouter un produit au panier
    path('cart/add/', views.AddToCartView.as_view(), name='add-to-cart'),
    
    # Mettre à jour la quantité d'un produit
    path('cart/update/', views.UpdateCartItemView.as_view(), name='update-cart-item'),
    
    # Supprimer un produit du panier
    path('cart/remove/<int:item_id>/', views.RemoveFromCartView.as_view(), name='remove-from-cart'),
    
    # Vider complètement le panier
    path('cart/clear/', views.ClearCartView.as_view(), name='clear-cart'),
    
    # === GESTION DES COMMANDES ===
    
    # Lister les commandes de l'utilisateur
    path('orders/', views.OrderListView.as_view(), name='order-list'),
    
    # Créer une nouvelle commande
    path('orders/create/', views.CreateOrderView.as_view(), name='create-order'),
    
    # Détails d'une commande spécifique
    path('orders/<int:order_id>/', views.OrderDetailView.as_view(), name='order-detail'),
    
    # Mettre à jour le statut d'une commande
    path('orders/<int:order_id>/status/', views.UpdateOrderStatusView.as_view(), name='update-order-status'),
    
    # Annuler une commande
    path('orders/<int:order_id>/cancel/', views.CancelOrderView.as_view(), name='cancel-order'),
    
    # === GESTION DES LIVRAISONS ===
    
    # Adresses de livraison de l'utilisateur
    path('shipping-addresses/', views.ShippingAddressListView.as_view(), name='shipping-addresses'),
    
    # Ajouter une nouvelle adresse
    path('shipping-addresses/add/', views.AddShippingAddressView.as_view(), name='add-shipping-address'),
    
    # Modifier une adresse existante
    path('shipping-addresses/<int:address_id>/', views.UpdateShippingAddressView.as_view(), name='update-shipping-address'),
    
    # Supprimer une adresse
    path('shipping-addresses/<int:address_id>/delete/', views.DeleteShippingAddressView.as_view(), name='delete-shipping-address'),
    
    # === SUIVI DES COMMANDES ===
    
    # Suivre le statut d'une commande
    path('orders/<int:order_id>/tracking/', views.OrderTrackingView.as_view(), name='order-tracking'),
    
    # Historique des commandes avec filtres
    path('orders/history/', views.OrderHistoryView.as_view(), name='order-history'),
    
    # Statistiques des commandes pour l'utilisateur
    path('orders/stats/', views.UserOrderStatsView.as_view(), name='user-order-stats'),
]






