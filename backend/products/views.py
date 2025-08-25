from rest_framework import generics, status, filters
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, Avg
from .models import Product, Category, Review
from .serializers import (
    ProductSerializer, ProductListSerializer, ProductDetailSerializer,
    CategorySerializer, ReviewSerializer
)


class CategoryListAPIView(generics.ListCreateAPIView):
    """
    API endpoint pour lister et créer des catégories
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']


class CategoryDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API endpoint pour récupérer, modifier et supprimer une catégorie
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ProductListAPIView(generics.ListCreateAPIView):
    """
    API endpoint pour lister et créer des produits
    """
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_active', 'stock']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price', 'rating', 'created_at']
    ordering = ['-created_at']
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtre par prix min/max
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        
        # Filtre par disponibilité
        in_stock = self.request.query_params.get('in_stock')
        if in_stock == 'true':
            queryset = queryset.filter(stock__gt=0)
        
        return queryset


class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API endpoint pour récupérer, modifier et supprimer un produit
    """
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def perform_destroy(self, instance):
        # Soft delete - marquer comme inactif au lieu de supprimer
        instance.is_active = False
        instance.save()


class ProductSearchAPIView(generics.ListAPIView):
    """
    API endpoint pour rechercher des produits
    """
    serializer_class = ProductListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        query = self.request.query_params.get('q', '')
        if query:
            return Product.objects.filter(
                Q(name__icontains=query) | 
                Q(description__icontains=query) |
                Q(category__name__icontains=query),
                is_active=True
            )
        return Product.objects.filter(is_active=True)


class ReviewListCreateAPIView(generics.ListCreateAPIView):
    """
    API endpoint pour lister et créer des avis
    """
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        product_id = self.kwargs.get('product_id')
        return Review.objects.filter(product_id=product_id)
    
    def perform_create(self, serializer):
        product_id = self.kwargs.get('product_id')
        product = Product.objects.get(id=product_id)
        serializer.save(user=self.request.user, product=product)
        
        # Mettre à jour la note moyenne du produit
        avg_rating = Review.objects.filter(product=product).aggregate(
            avg=Avg('rating')
        )['avg']
        if avg_rating:
            product.rating = round(avg_rating, 2)
            product.save()


class ReviewDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API endpoint pour récupérer, modifier et supprimer un avis
    """
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        product_id = self.kwargs.get('product_id')
        return Review.objects.filter(product_id=product_id)


class ProductStatsAPIView(generics.GenericAPIView):
    """
    API endpoint pour les statistiques des produits
    """
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get(self, request):
        total_products = Product.objects.filter(is_active=True).count()
        products_in_stock = Product.objects.filter(stock__gt=0, is_active=True).count()
        avg_price = Product.objects.filter(is_active=True).aggregate(
            avg=Avg('price')
        )['avg'] or 0
        
        stats = {
            'total_products': total_products,
            'products_in_stock': products_in_stock,
            'average_price': round(float(avg_price), 2),
            'categories_count': Category.objects.count()
        }
        
        return Response(stats)


