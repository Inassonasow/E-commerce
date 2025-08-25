import React, { useState } from 'react';
import './SearchFilters.css';

const SearchFilters = ({ onSearch, onFilterChange, categories = [] }) => {
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('');
  const [priceRange, setPriceRange] = useState({ min: '', max: '' });
  const [sortBy, setSortBy] = useState('newest');
  const [isExpanded, setIsExpanded] = useState(false);

  // S'assurer que categories est un tableau
  const safeCategories = Array.isArray(categories) ? categories : [];

  const handleSearch = (e) => {
    e.preventDefault();
    onSearch({
      query: searchTerm,
      category: selectedCategory,
      minPrice: priceRange.min,
      maxPrice: priceRange.max,
      sortBy
    });
  };

  const handleFilterChange = (filterType, value) => {
    let newFilters = {};
    
    switch (filterType) {
      case 'category':
        setSelectedCategory(value);
        newFilters = { category: value, minPrice: priceRange.min, maxPrice: priceRange.max, sortBy };
        break;
      case 'minPrice':
        setPriceRange(prev => ({ ...prev, min: value }));
        newFilters = { category: selectedCategory, minPrice: value, maxPrice: priceRange.max, sortBy };
        break;
      case 'maxPrice':
        setPriceRange(prev => ({ ...prev, max: value }));
        newFilters = { category: selectedCategory, minPrice: priceRange.min, maxPrice: value, sortBy };
        break;
      case 'sortBy':
        setSortBy(value);
        newFilters = { category: selectedCategory, minPrice: priceRange.min, maxPrice: priceRange.max, sortBy: value };
        break;
      default:
        break;
    }
    
    onFilterChange(newFilters);
  };

  const clearFilters = () => {
    setSearchTerm('');
    setSelectedCategory('');
    setPriceRange({ min: '', max: '' });
    setSortBy('newest');
    
    onFilterChange({
      category: '',
      minPrice: '',
      maxPrice: '',
      sortBy: 'newest'
    });
  };

  const toggleExpanded = () => {
    setIsExpanded(!isExpanded);
  };

  return (
    <div className="search-filters">
      {/* Barre de recherche principale */}
      <div className="search-hero">
        <div className="search-hero-content">
          <h2 className="search-hero-title">
            <span className="search-icon">🔍</span>
            Trouvez vos produits préférés
          </h2>
          <p className="search-hero-subtitle">
            Des milliers de produits à portée de main
          </p>
        </div>
        
        <form onSubmit={handleSearch} className="search-hero-form">
          <div className="search-input-wrapper">
            <div className="search-input-icon">🔍</div>
            <input
              type="text"
              placeholder="Que recherchez-vous aujourd'hui ?"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="search-hero-input"
            />
            <button type="submit" className="search-hero-btn">
              <span className="btn-text">Rechercher</span>
              <span className="btn-icon">🚀</span>
            </button>
          </div>
        </form>
      </div>

      {/* Section des filtres avancés */}
      <div className="filters-advanced">
        <div className="filters-header">
          <h3 className="filters-title">
            <span className="filters-icon">⚡</span>
            Filtres avancés
          </h3>
          <button 
            className="expand-toggle-btn"
            onClick={toggleExpanded}
          >
            <span className="toggle-text">
              {isExpanded ? 'Masquer' : 'Afficher'} les filtres
            </span>
            <span className={`toggle-icon ${isExpanded ? 'expanded' : ''}`}>
              ▼
            </span>
          </button>
        </div>

        <div className={`filters-content ${isExpanded ? 'expanded' : ''}`}>
          <div className="filters-grid">
            {/* Filtre Catégorie */}
            <div className="filter-card">
              <div className="filter-header">
                <span className="filter-icon">🏷️</span>
                <label className="filter-label">Catégorie</label>
              </div>
              <select
                value={selectedCategory}
                onChange={(e) => handleFilterChange('category', e.target.value)}
                className="filter-select-modern"
              >
                <option value="">Toutes les catégories</option>
                {safeCategories.map(category => (
                  <option key={category.id} value={category.id}>
                    {category.name}
                  </option>
                ))}
              </select>
            </div>

            {/* Filtre Prix */}
            <div className="filter-card">
              <div className="filter-header">
                <span className="filter-icon">💰</span>
                <label className="filter-label">Prix (FCFA)</label>
              </div>
              <div className="price-range-container">
                <div className="price-input-group">
                  <span className="price-currency">FCFA</span>
                  <input
                    type="number"
                    placeholder="Min"
                    value={priceRange.min}
                    onChange={(e) => handleFilterChange('minPrice', e.target.value)}
                    className="price-input-modern"
                    min="0"
                    step="100"
                  />
                </div>
                <div className="price-separator-modern">
                  <span className="separator-line"></span>
                  <span className="separator-text">à</span>
                  <span className="separator-line"></span>
                </div>
                <div className="price-input-group">
                  <span className="price-currency">FCFA</span>
                  <input
                    type="number"
                    placeholder="Max"
                    value={priceRange.max}
                    onChange={(e) => handleFilterChange('maxPrice', e.target.value)}
                    className="price-input-modern"
                    min="0"
                    step="100"
                  />
                </div>
              </div>
            </div>

            {/* Filtre Tri */}
            <div className="filter-card">
              <div className="filter-header">
                <span className="filter-icon">📊</span>
                <label className="filter-label">Trier par</label>
              </div>
              <select
                value={sortBy}
                onChange={(e) => handleFilterChange('sortBy', e.target.value)}
                className="filter-select-modern"
              >
                <option value="newest">🆕 Plus récents</option>
                <option value="oldest">📅 Plus anciens</option>
                <option value="price_asc">📈 Prix croissant</option>
                <option value="price_desc">📉 Prix décroissant</option>
                <option value="rating">⭐ Meilleures notes</option>
                <option value="name">🔤 Nom A-Z</option>
              </select>
            </div>
          </div>

          {/* Bouton d'action */}
          <div className="filters-actions">
            <button
              type="button"
              onClick={clearFilters}
              className="clear-filters-btn-modern"
            >
              <span className="clear-icon">🗑️</span>
              <span className="clear-text">Effacer tous les filtres</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SearchFilters;
