from django.urls import path
from .views import (
    ProductListAPIView, ProductDetailAPIView, ProductSearchAPIView,
    CategoryListAPIView, CategoryDetailAPIView,
    ReviewListCreateAPIView, ReviewDetailAPIView, ProductStatsAPIView
)

app_name = 'products'

urlpatterns = [
    # Produits
    path('products/', ProductListAPIView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view(), name='product-detail'),
    path('products/search/', ProductSearchAPIView.as_view(), name='product-search'),
    path('products/stats/', ProductStatsAPIView.as_view(), name='product-stats'),
    
    # Catégories
    path('categories/', CategoryListAPIView.as_view(), name='category-list'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    
    # Avis
    path('products/<int:product_id>/reviews/', ReviewListCreateAPIView.as_view(), name='review-list'),
    path('products/<int:product_id>/reviews/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
]


