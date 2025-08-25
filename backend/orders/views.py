from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db import transaction
from django.utils import timezone
from decimal import Decimal
import uuid

from .models import Cart, CartItem, Order, OrderItem
from products.models import Product
from .serializers import (
    CartSerializer, CartItemSerializer, OrderSerializer, OrderItemSerializer
)


class CartView(generics.RetrieveAPIView):
    """
    Vue pour afficher le contenu du panier de l'utilisateur connecté
    Récupère automatiquement le panier de l'utilisateur
    """
    
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        """Récupère ou crée le panier de l'utilisateur connecté"""
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        return cart


class AddToCartView(generics.CreateAPIView):
    """
    Vue pour ajouter un produit au panier
    Valide le stock et ajoute le produit avec la quantité spécifiée
    """
    
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated]
    
    def create(self, request, *args, **kwargs):
        """Ajoute un produit au panier avec validation"""
        
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            # Récupérer ou créer le panier
            cart, created = Cart.objects.get_or_create(user=request.user)
            
            # Récupérer le produit
            product_id = serializer.validated_data['product']
            quantity = serializer.validated_data['quantity']
            
            try:
                product = Product.objects.get(id=product_id, is_active=True)
            except Product.DoesNotExist:
                return Response({
                    'message': 'Produit non trouvé ou indisponible',
                    'error': 'PRODUCT_NOT_FOUND'
                }, status=status.HTTP_404_NOT_FOUND)
            
            # Vérifier le stock disponible
            if product.stock < quantity:
                return Response({
                    'message': f'Stock insuffisant. Disponible: {product.stock}',
                    'error': 'INSUFFICIENT_STOCK',
                    'available_stock': product.stock
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Vérifier si le produit est déjà dans le panier
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                product=product,
                defaults={'quantity': quantity}
            )
            
            if not created:
                # Mettre à jour la quantité si le produit existe déjà
                new_quantity = cart_item.quantity + quantity
                if new_quantity > product.stock:
                    return Response({
                        'message': f'Quantité totale dépasserait le stock disponible',
                        'error': 'QUANTITY_EXCEEDS_STOCK',
                        'available_stock': product.stock,
                        'current_quantity': cart_item.quantity
                    }, status=status.HTTP_400_BAD_REQUEST)
                
                cart_item.quantity = new_quantity
                cart_item.save()
            
            # Mettre à jour le panier
            cart.save()
            
            return Response({
                'message': f'{product.name} ajouté au panier ! 🛒',
                'cart_item': CartItemSerializer(cart_item).data,
                'cart_total': cart.total_price,
                'cart_items_count': cart.total_items
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'message': 'Erreur lors de l\'ajout au panier',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class UpdateCartItemView(generics.UpdateAPIView):
    """
    Vue pour mettre à jour la quantité d'un produit dans le panier
    Valide le stock disponible avant la mise à jour
    """
    
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        """Récupère l'élément du panier à modifier"""
        cart_item_id = self.request.data.get('cart_item_id')
        if not cart_item_id:
            raise ValueError("ID de l'élément du panier requis")
        
        cart_item = get_object_or_404(
            CartItem,
            id=cart_item_id,
            cart__user=self.request.user
        )
        return cart_item
    
    def update(self, request, *args, **kwargs):
        """Met à jour la quantité avec validation du stock"""
        
        cart_item = self.get_object()
        new_quantity = request.data.get('quantity', 1)
        
        # Vérifier le stock disponible
        if new_quantity > cart_item.product.stock:
            return Response({
                'message': f'Stock insuffisant. Disponible: {cart_item.product.stock}',
                'error': 'INSUFFICIENT_STOCK',
                'available_stock': cart_item.product.stock
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Mettre à jour la quantité
        cart_item.quantity = new_quantity
        cart_item.save()
        
        # Mettre à jour le panier
        cart_item.cart.save()
        
        return Response({
            'message': 'Quantité mise à jour avec succès ! ✅',
            'cart_item': CartItemSerializer(cart_item).data,
            'cart_total': cart_item.cart.total_price,
            'cart_items_count': cart_item.cart.total_items
        }, status=status.HTTP_200_OK)


class RemoveFromCartView(generics.DestroyAPIView):
    """
    Vue pour supprimer un produit du panier
    Supprime l'élément spécifié et met à jour le panier
    """
    
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        """Récupère l'élément du panier à supprimer"""
        item_id = self.kwargs.get('item_id')
        cart_item = get_object_or_404(
            CartItem,
            id=item_id,
            cart__user=self.request.user
        )
        return cart_item
    
    def destroy(self, request, *args, **kwargs):
        """Supprime l'élément du panier"""
        
        cart_item = self.get_object()
        product_name = cart_item.product.name
        cart = cart_item.cart
        
        # Supprimer l'élément
        cart_item.delete()
        
        # Mettre à jour le panier
        cart.save()
        
        return Response({
            'message': f'{product_name} supprimé du panier ! 🗑️',
            'cart_total': cart.total_price,
            'cart_items_count': cart.total_items
        }, status=status.HTTP_200_OK)


class ClearCartView(generics.GenericAPIView):
    """
    Vue pour vider complètement le panier
    Supprime tous les éléments du panier de l'utilisateur
    """
    
    permission_classes = [IsAuthenticated]
    
    def post(self, request, *args, **kwargs):
        """Vide complètement le panier"""
        
        try:
            cart = Cart.objects.get(user=request.user)
            items_count = cart.items.count()
            
            # Supprimer tous les éléments
            cart.items.all().delete()
            
            # Mettre à jour le panier
            cart.save()
            
            return Response({
                'message': f'Panier vidé avec succès ! {items_count} article(s) supprimé(s) 🗑️',
                'cart_total': 0,
                'cart_items_count': 0
            }, status=status.HTTP_200_OK)
            
        except Cart.DoesNotExist:
            return Response({
                'message': 'Aucun panier trouvé',
                'error': 'CART_NOT_FOUND'
            }, status=status.HTTP_404_NOT_FOUND)


class OrderListView(generics.ListAPIView):
    """
    Vue pour lister les commandes de l'utilisateur connecté
    Affiche l'historique des commandes avec pagination
    """
    
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Récupère les commandes de l'utilisateur connecté"""
        return Order.objects.filter(user=self.request.user).order_by('-created_at')


class CreateOrderView(generics.CreateAPIView):
    """
    Vue pour créer une nouvelle commande
    Convertit le panier en commande avec validation complète
    """
    
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        """Crée une commande à partir du panier"""
        
        try:
            # Récupérer le panier de l'utilisateur
            cart = Cart.objects.get(user=request.user)
            
            if cart.items.count() == 0:
                return Response({
                    'message': 'Votre panier est vide',
                    'error': 'EMPTY_CART'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Vérifier le stock de tous les produits
            for cart_item in cart.items.all():
                if cart_item.quantity > cart_item.product.stock:
                    return Response({
                        'message': f'Stock insuffisant pour {cart_item.product.name}',
                        'error': 'INSUFFICIENT_STOCK',
                        'product': cart_item.product.name,
                        'requested': cart_item.quantity,
                        'available': cart_item.product.stock
                    }, status=status.HTTP_400_BAD_REQUEST)
            
            # Créer la commande
            order = Order.objects.create(
                user=request.user,
                order_number=f"ORD-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}",
                total_amount=cart.total_price,
                shipping_address=request.data.get('shipping_address', ''),
                payment_method=request.data.get('payment_method', 'CARD')
            )
            
            # Créer les éléments de commande
            order_items = []
            for cart_item in cart.items.all():
                order_item = OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    price=cart_item.product.price
                )
                order_items.append(order_item)
                
                # Mettre à jour le stock
                cart_item.product.stock -= cart_item.quantity
                cart_item.product.save()
            
            # Vider le panier
            cart.items.all().delete()
            cart.save()
            
            return Response({
                'message': 'Commande créée avec succès ! 🎉',
                'order': OrderSerializer(order).data,
                'order_number': order.order_number,
                'total_amount': str(order.total_amount)
            }, status=status.HTTP_201_CREATED)
            
        except Cart.DoesNotExist:
            return Response({
                'message': 'Aucun panier trouvé',
                'error': 'CART_NOT_FOUND'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'message': 'Erreur lors de la création de la commande',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class OrderDetailView(generics.RetrieveAPIView):
    """
    Vue pour afficher les détails d'une commande spécifique
    Inclut tous les éléments et informations de la commande
    """
    
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Récupère les commandes de l'utilisateur connecté"""
        return Order.objects.filter(user=self.request.user)


class UpdateOrderStatusView(generics.UpdateAPIView):
    """
    Vue pour mettre à jour le statut d'une commande
    Permet aux administrateurs de modifier le statut
    """
    
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Récupère les commandes de l'utilisateur connecté"""
        return Order.objects.filter(user=self.request.user)
    
    def update(self, request, *args, **kwargs):
        """Met à jour le statut de la commande"""
        
        order = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in dict(Order.STATUS_CHOICES):
            return Response({
                'message': 'Statut invalide',
                'error': 'INVALID_STATUS',
                'valid_statuses': dict(Order.STATUS_CHOICES)
            }, status=status.HTTP_400_BAD_REQUEST)
        
        order.status = new_status
        order.save()
        
        return Response({
            'message': f'Statut de la commande mis à jour : {new_status} ✅',
            'order': OrderSerializer(order).data
        }, status=status.HTTP_200_OK)


class CancelOrderView(generics.GenericAPIView):
    """
    Vue pour annuler une commande
    Restaure le stock et marque la commande comme annulée
    """
    
    permission_classes = [IsAuthenticated]
    
    @transaction.atomic
    def post(self, request, *args, **kwargs):
        """Annule une commande et restaure le stock"""
        
        order_id = self.kwargs.get('order_id')
        
        try:
            order = Order.objects.get(
                id=order_id,
                user=request.user,
                status__in=['PENDING', 'CONFIRMED']
            )
            
            # Restaurer le stock
            for order_item in order.items.all():
                order_item.product.stock += order_item.quantity
                order_item.product.save()
            
            # Marquer la commande comme annulée
            order.status = 'CANCELLED'
            order.save()
            
            return Response({
                'message': 'Commande annulée avec succès ! ✅',
                'order': OrderSerializer(order).data
            }, status=status.HTTP_200_OK)
            
        except Order.DoesNotExist:
            return Response({
                'message': 'Commande non trouvée ou ne peut pas être annulée',
                'error': 'ORDER_NOT_FOUND_OR_NOT_CANCELLABLE'
            }, status=status.HTTP_404_NOT_FOUND)


# Vues pour les adresses de livraison (à implémenter plus tard)
class ShippingAddressListView(generics.ListAPIView):
    """Vue pour lister les adresses de livraison"""
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return []  # À implémenter


class AddShippingAddressView(generics.CreateAPIView):
    """Vue pour ajouter une adresse de livraison"""
    permission_classes = [IsAuthenticated]
    
    def create(self, request, *args, **kwargs):
        return Response({
            'message': 'Fonctionnalité à implémenter prochainement'
        }, status=status.HTTP_501_NOT_IMPLEMENTED)


class UpdateShippingAddressView(generics.UpdateAPIView):
    """Vue pour modifier une adresse de livraison"""
    permission_classes = [IsAuthenticated]
    
    def update(self, request, *args, **kwargs):
        return Response({
            'message': 'Fonctionnalité à implémenter prochainement'
        }, status=status.HTTP_501_NOT_IMPLEMENTED)


class DeleteShippingAddressView(generics.DestroyAPIView):
    """Vue pour supprimer une adresse de livraison"""
    permission_classes = [IsAuthenticated]
    
    def destroy(self, request, *args, **kwargs):
        return Response({
            'message': 'Fonctionnalité à implémenter prochainement'
        }, status=status.HTTP_501_NOT_IMPLEMENTED)


# Vues pour le suivi des commandes (à implémenter plus tard)
class OrderTrackingView(generics.RetrieveAPIView):
    """Vue pour suivre le statut d'une commande"""
    permission_classes = [IsAuthenticated]
    
    def retrieve(self, request, *args, **kwargs):
        return Response({
            'message': 'Fonctionnalité à implémenter prochainement'
        }, status=status.HTTP_501_NOT_IMPLEMENTED)


class OrderHistoryView(generics.ListAPIView):
    """Vue pour l'historique des commandes avec filtres"""
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)


class UserOrderStatsView(generics.GenericAPIView):
    """Vue pour les statistiques des commandes de l'utilisateur"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, *args, **kwargs):
        """Récupère les statistiques des commandes"""
        
        user = request.user
        orders = Order.objects.filter(user=user)
        
        # Calculer les statistiques
        total_orders = orders.count()
        total_spent = sum(order.total_amount for order in orders)
        pending_orders = orders.filter(status='PENDING').count()
        completed_orders = orders.filter(status='DELIVERED').count()
        
        # Commande la plus récente
        latest_order = orders.order_by('-created_at').first()
        
        stats = {
            'total_orders': total_orders,
            'total_spent': str(total_spent),
            'pending_orders': pending_orders,
            'completed_orders': completed_orders,
            'latest_order_date': latest_order.created_at if latest_order else None,
            'average_order_value': str(total_spent / total_orders) if total_orders > 0 else '0.00'
        }
        
        return Response({
            'message': 'Statistiques récupérées avec succès ! 📊',
            'stats': stats
        }, status=status.HTTP_200_OK)
