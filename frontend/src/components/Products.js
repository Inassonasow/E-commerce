import React, { useState, useEffect } from 'react';
import axios from 'axios';
import ProductCard from './ProductCard';
import SearchFilters from './SearchFilters';
import HeroSection from './HeroSection';
import FeaturedProducts from './FeaturedProducts';
import './Products.css';

const Products = () => {
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [filters, setFilters] = useState({});

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        
        // Charger les catégories
        console.log('🔄 Chargement des catégories...');
        const categoriesResponse = await axios.get('/categories/');
        console.log('📊 Réponse catégories:', categoriesResponse.data);
        
        // Gérer la pagination Django - extraire results ou utiliser data directement
        const categoriesData = categoriesResponse.data.results || categoriesResponse.data;
        console.log('📋 Données catégories extraites:', categoriesData);
        
        setCategories(Array.isArray(categoriesData) ? categoriesData : []);
        
        // Charger les produits
        console.log('🔄 Chargement des produits...');
        const productsResponse = await axios.get('/products/');
        console.log('📊 Réponse produits:', productsResponse.data);
        
        // Gérer la pagination Django - extraire results ou utiliser data directement
        const productsData = productsResponse.data.results || productsResponse.data;
        console.log('📋 Données produits extraites:', productsData);
        
        setProducts(Array.isArray(productsData) ? productsData : []);
        
        setError(null);
      } catch (err) {
        console.error('❌ Erreur lors du chargement:', err);
        setError('Erreur lors du chargement des données. Veuillez réessayer.');
        setCategories([]);
        setProducts([]);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  const handleSearch = async (searchParams) => {
    try {
      setLoading(true);
      const params = new URLSearchParams();
      
      if (searchParams.query) params.append('search', searchParams.query);
      if (searchParams.category) params.append('category', searchParams.category);
      if (searchParams.minPrice) params.append('min_price', searchParams.minPrice);
      if (searchParams.maxPrice) params.append('max_price', searchParams.maxPrice);
      if (searchParams.sortBy) params.append('ordering', searchParams.sortBy);
      
      const response = await axios.get(`/products/?${params.toString()}`);
      const productsData = response.data.results || response.data;
      setProducts(Array.isArray(productsData) ? productsData : []);
      setError(null);
    } catch (err) {
      console.error('Erreur lors de la recherche:', err);
      setError('Erreur lors de la recherche. Veuillez réessayer.');
      setProducts([]);
    } finally {
      setLoading(false);
    }
  };

  const handleFilterChange = (newFilters) => {
    setFilters(newFilters);
    handleSearch(newFilters);
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="loading-spinner"></div>
        <p>Chargement des produits...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-container">
        <div className="error-icon">⚠️</div>
        <h2>Erreur</h2>
        <p>{error}</p>
        <button onClick={() => window.location.reload()} className="retry-btn">
          Réessayer
        </button>
      </div>
    );
  }

  // Vérifier que les produits sont valides
  const validProducts = products.filter(product => 
    product && 
    typeof product === 'object' && 
    product.id && 
    product.name
  );

  console.log('🔍 Produits valides:', validProducts);

  return (
    <div className="home-page">
      {/* Section Héro */}
      <HeroSection />
      
      {/* Produits en vedette */}
      {validProducts.length > 0 && (
        <FeaturedProducts products={validProducts.slice(0, 8)} />
      )}
      
      {/* Section produits principaux */}
      <div className="main-products-section">
        <div className="section-header">
          <h2 className="section-title">🛍️ Tous nos Produits</h2>
          <p className="section-subtitle">Découvrez notre catalogue complet</p>
        </div>
        
        <SearchFilters 
          onSearch={handleSearch}
          onFilterChange={handleFilterChange}
          categories={categories}
        />
        
        {validProducts.length === 0 ? (
          <div className="no-products">
            <div className="no-products-icon">📦</div>
            <h2>Aucun produit disponible</h2>
            <p>Il n'y a pas encore de produits dans le catalogue.</p>
            <p>Vérifiez les filtres ou revenez plus tard.</p>
          </div>
        ) : (
          <div className="products-grid">
            {validProducts.map(product => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        )}
        
        {validProducts.length > 0 && (
          <div className="products-info">
            <p>{validProducts.length} produit{validProducts.length > 1 ? 's' : ''} trouvé{validProducts.length > 1 ? 's' : ''}</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default Products;


