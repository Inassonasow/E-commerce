import React, { useState, useEffect } from 'react';
import './FeaturedProducts.css';

const FeaturedProducts = ({ products = [] }) => {
  const [currentSlide, setCurrentSlide] = useState(0);
  const [isAutoPlaying, setIsAutoPlaying] = useState(true);

  // Vérifier que les produits sont valides et ont les bonnes propriétés
  const safeProducts = products.filter(product => 
    product && 
    typeof product === 'object' && 
    product.id && 
    product.name &&
    typeof product.name === 'string'
  );

  // Associer chaque produit à une vraie image
  const getProductImage = (productName) => {
    if (!productName || typeof productName !== 'string') {
      return 'https://images.unsplash.com/photo-1560472354-b33ff0c44a43?w=400&h=400&fit=crop';
    }

    const imageMap = {
      'Casque audio': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400&h=400&fit=crop',
      'Vase décoratif': 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=400&fit=crop',
      'Livre électronique': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400&h=400&fit=crop',
      'Lampe de bureau': 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400&h=400&fit=crop',
      'Montre connectée': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop',
      'Sac à dos': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop',
      'Appareil photo': 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=400&h=400&fit=crop',
      'Enceinte Bluetooth': 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400&h=400&fit=crop'
    };
    
    return imageMap[productName] || 'https://images.unsplash.com/photo-1560472354-b33ff0c44a43?w=400&h=400&fit=crop';
  };

  // Créer les produits en vedette avec des données sécurisées
  const featuredProducts = safeProducts.slice(0, 8).map(product => {
    const safeName = typeof product.name === 'string' ? product.name : 'Produit sans nom';
    const safeCategory = typeof product.category === 'string' ? product.category : 
                        (product.category && typeof product.category === 'object' ? product.category.name : 'Général');
    const safePrice = typeof product.price === 'number' ? product.price : 
                     (typeof product.price === 'string' ? parseFloat(product.price) : Math.floor(Math.random() * 1000) + 100);
    
    // Utiliser l'image de l'API si elle existe, sinon utiliser notre mapping
    const productImage = product.image && product.image.startsWith('http') ? 
                        product.image : getProductImage(safeName);
    
    return {
      id: product.id || Math.random(),
      name: safeName,
      category: safeCategory,
      price: safePrice,
      image: productImage,
      rating: product.rating ? parseFloat(product.rating) : (Math.random() * 2 + 3).toFixed(1),
      reviews: Math.floor(Math.random() * 2000) + 100,
      badge: ["🔥 Populaire", "⭐ Nouveau", "💎 Premium", "🎯 Recommandé", "🚀 Tendance", "🏆 Best-seller"][Math.floor(Math.random() * 6)]
    };
  });

  const slidesPerView = 4;
  const totalSlides = Math.ceil(featuredProducts.length / slidesPerView);

  // Auto-play des slides
  useEffect(() => {
    if (!isAutoPlaying || totalSlides <= 1) return;

    const interval = setInterval(() => {
      setCurrentSlide((prev) => (prev + 1) % totalSlides);
    }, 4000);

    return () => clearInterval(interval);
  }, [isAutoPlaying, totalSlides]);

  const goToSlide = (index) => {
    setCurrentSlide(index);
    setIsAutoPlaying(false);
    setTimeout(() => setIsAutoPlaying(true), 8000);
  };

  const nextSlide = () => {
    setCurrentSlide((prev) => (prev + 1) % totalSlides);
    setIsAutoPlaying(false);
    setTimeout(() => setIsAutoPlaying(true), 8000);
  };

  const prevSlide = () => {
    setCurrentSlide((prev) => (prev - 1 + totalSlides) % totalSlides);
    setIsAutoPlaying(false);
    setTimeout(() => setIsAutoPlaying(true), 8000);
  };

  const getProductsForSlide = (slideIndex) => {
    const startIndex = slideIndex * slidesPerView;
    return featuredProducts.slice(startIndex, startIndex + slidesPerView);
  };

  // Debug - afficher les produits reçus
  console.log('🔍 FeaturedProducts - Produits reçus:', products);
  console.log('🔍 FeaturedProducts - Produits sécurisés:', safeProducts);
  console.log('🔍 FeaturedProducts - Produits en vedette:', featuredProducts);

  if (featuredProducts.length === 0) {
    return (
      <section className="featured-products">
        <div className="section-header">
          <div className="header-content">
            <h2 className="section-title">🔥 Produits en Vedette</h2>
            <p className="section-subtitle">Découvrez nos produits les plus populaires et tendance</p>
          </div>
        </div>
        <div style={{ textAlign: 'center', padding: '40px' }}>
          <p>Aucun produit en vedette disponible pour le moment.</p>
          <p>Produits reçus: {products.length}</p>
          <p>Produits sécurisés: {safeProducts.length}</p>
        </div>
      </section>
    );
  }

  return (
    <section className="featured-products">
      <div className="section-header">
        <div className="header-content">
          <h2 className="section-title">🔥 Produits en Vedette</h2>
          <p className="section-subtitle">Découvrez nos produits les plus populaires et tendance</p>
        </div>
      </div>

      <div className="products-carousel">
        <div className="carousel-container">
          {Array.from({ length: totalSlides }, (_, index) => (
            <div
              key={index}
              className={`carousel-slide ${index === currentSlide ? 'active' : ''}`}
            >
              <div className="products-grid">
                {getProductsForSlide(index).map((product) => (
                  <div key={product.id} className="featured-product-card">
                    <div className="product-badge">{product.badge}</div>
                    <div className="product-image">
                      <img src={product.image} alt={product.name} />
                    </div>
                    <div className="product-info">
                      <h3 className="product-name">{product.name}</h3>
                      <p className="product-category">{product.category}</p>
                      <div className="product-rating">
                        <span className="stars">
                          {'⭐'.repeat(Math.floor(product.rating))}
                          {product.rating % 1 !== 0 && '⭐'}
                        </span>
                        <span className="rating-value">{product.rating}</span>
                        <span className="reviews-count">({product.reviews})</span>
                      </div>
                      <div className="product-price">
                        <span className="price-value">{product.price.toLocaleString()}</span>
                        <span className="price-currency"> FCFA</span>
                      </div>
                    </div>
                    <button className="add-to-cart-btn">
                      🛒 Ajouter au panier
                    </button>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>

        {/* Navigation */}
        {totalSlides > 1 && (
          <>
            <button className="carousel-nav prev" onClick={prevSlide}>
              ‹
            </button>
            <button className="carousel-nav next" onClick={nextSlide}>
              ›
            </button>

            {/* Indicateurs */}
            <div className="carousel-indicators">
              {Array.from({ length: totalSlides }, (_, index) => (
                <button
                  key={index}
                  className={`indicator ${index === currentSlide ? 'active' : ''}`}
                  onClick={() => goToSlide(index)}
                />
              ))}
            </div>
          </>
        )}
      </div>

      {/* Statistiques */}
      <div className="stats-section">
        <div className="stat-item">
          <div className="stat-icon">🚀</div>
          <div className="stat-content">
            <h3 className="stat-value">50K+</h3>
            <p className="stat-label">Produits vendus</p>
          </div>
        </div>
        <div className="stat-item">
          <div className="stat-icon">👥</div>
          <div className="stat-content">
            <h3 className="stat-value">25K+</h3>
            <p className="stat-label">Clients satisfaits</p>
          </div>
        </div>
        <div className="stat-item">
          <div className="stat-icon">⭐</div>
          <div className="stat-content">
            <h3 className="stat-value">4.8/5</h3>
            <p className="stat-label">Note moyenne</p>
          </div>
        </div>
        <div className="stat-item">
          <div className="stat-icon">🚚</div>
          <div className="stat-content">
            <h3 className="stat-value">24h</h3>
            <p className="stat-label">Livraison rapide</p>
          </div>
        </div>
      </div>
    </section>
  );
};

export default FeaturedProducts;
