import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import './HeroSection.css';

const HeroSection = () => {
  const [currentSlide, setCurrentSlide] = useState(0);
  const [isAutoPlaying, setIsAutoPlaying] = useState(true);

  const heroSlides = [
    {
      id: 1,
      title: "🎉 Soldes d'Été !",
      subtitle: "Jusqu'à -70% sur une sélection de produits",
      description: "Profitez de nos offres exceptionnelles et économisez gros sur vos achats préférés",
      cta: "Voir les offres",
      ctaLink: "/soldes",
      background: "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
      image: "🛍️"
    },
    {
      id: 2,
      title: "🚚 Livraison Gratuite",
      subtitle: "Pour toute commande supérieure à 25 000 FCFA",
      description: "Recevez vos produits chez vous sans frais supplémentaires",
      cta: "Commander maintenant",
      ctaLink: "/products",
      background: "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
      image: "📦"
    },
    {
      id: 3,
      title: "💳 Paiement Sécurisé",
      subtitle: "Orange Money, Wave et plus encore",
      description: "Paiements 100% sécurisés avec vos méthodes préférées",
      cta: "Découvrir",
      ctaLink: "/payment",
      background: "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)",
      image: "🔒"
    }
  ];

  // Auto-play des slides
  useEffect(() => {
    if (!isAutoPlaying) return;

    const interval = setInterval(() => {
      setCurrentSlide((prev) => (prev + 1) % heroSlides.length);
    }, 5000);

    return () => clearInterval(interval);
  }, [isAutoPlaying, heroSlides.length]);

  const goToSlide = (index) => {
    setCurrentSlide(index);
    setIsAutoPlaying(false);
    // Redémarrer l'auto-play après 10 secondes
    setTimeout(() => setIsAutoPlaying(true), 10000);
  };

  const nextSlide = () => {
    setCurrentSlide((prev) => (prev + 1) % heroSlides.length);
    setIsAutoPlaying(false);
    setTimeout(() => setIsAutoPlaying(true), 10000);
  };

  const prevSlide = () => {
    setCurrentSlide((prev) => (prev - 1 + heroSlides.length) % heroSlides.length);
    setIsAutoPlaying(false);
    setTimeout(() => setIsAutoPlaying(true), 10000);
  };

  return (
    <section className="hero-section">
      {/* Slides */}
      <div className="hero-slides">
        {heroSlides.map((slide, index) => (
          <div
            key={slide.id}
            className={`hero-slide ${index === currentSlide ? 'active' : ''}`}
            style={{ background: slide.background }}
          >
            <div className="hero-content">
              <div className="hero-text">
                <h1 className="hero-title">{slide.title}</h1>
                <h2 className="hero-subtitle">{slide.subtitle}</h2>
                <p className="hero-description">{slide.description}</p>
                <Link to={slide.ctaLink} className="hero-cta">
                  {slide.cta}
                </Link>
              </div>
              <div className="hero-image">
                <div className="hero-icon">{slide.image}</div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Navigation des slides */}
      <div className="hero-navigation">
        <button className="nav-btn prev-btn" onClick={prevSlide}>
          ‹
        </button>
        <button className="nav-btn next-btn" onClick={nextSlide}>
          ›
        </button>
      </div>

      {/* Indicateurs des slides */}
      <div className="hero-indicators">
        {heroSlides.map((_, index) => (
          <button
            key={index}
            className={`indicator ${index === currentSlide ? 'active' : ''}`}
            onClick={() => goToSlide(index)}
          />
        ))}
      </div>

      {/* Overlay promotionnel */}
      <div className="hero-overlay">
        <div className="promo-badge">
          <span className="promo-text">🔥 OFFRE LIMITÉE</span>
          <div className="countdown">
            <span className="countdown-label">Se termine dans :</span>
            <div className="countdown-timer">
              <span className="time-unit">23</span>
              <span className="time-separator">:</span>
              <span className="time-unit">45</span>
              <span className="time-separator">:</span>
              <span className="time-unit">12</span>
            </div>
            <span className="time-labels">H M S</span>
          </div>
        </div>
      </div>

      {/* Barre de recherche rapide */}
      <div className="hero-search">
        <div className="search-container">
          <input
            type="text"
            placeholder="Que recherchez-vous aujourd'hui ?"
            className="search-input"
          />
          <button className="search-btn">
            🔍 Rechercher
          </button>
        </div>
        <div className="search-suggestions">
          <span className="suggestion-label">Suggestions :</span>
          <span className="suggestion">Smartphones</span>
          <span className="suggestion">Vêtements</span>
          <span className="suggestion">Électronique</span>
        </div>
      </div>
    </section>
  );
};

export default HeroSection;

