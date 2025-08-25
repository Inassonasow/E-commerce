import React from 'react';
import { useCart } from '../context/CartContext';
import './CartItem.css';

const CartItem = ({ item }) => {
  const { updateQuantity, removeFromCart } = useCart();

  const handleQuantityChange = (newQuantity) => {
    if (newQuantity > 0) {
      updateQuantity(item.id, newQuantity);
    }
  };

  const handleRemove = () => {
    removeFromCart(item.id);
  };

  // Conversion du prix en FCFA (1 EUR = 655.957 FCFA)
  const priceInFCFA = Math.round(item.price * 655.957);
  const totalPriceInFCFA = Math.round((item.price * item.quantity) * 655.957);

  return (
    <div className="cart-item">
      <div className="cart-item-image">
        {item.image ? (
          <img src={item.image} alt={item.name} />
        ) : (
          <div className="no-image">
            <span>🖼️</span>
          </div>
        )}
      </div>
      
      <div className="cart-item-details">
        <h4 className="cart-item-name">{item.name}</h4>
        <p className="cart-item-price">{priceInFCFA.toLocaleString()} FCFA</p>
      </div>
      
      <div className="cart-item-quantity">
        <button 
          className="quantity-btn"
          onClick={() => handleQuantityChange(item.quantity - 1)}
          disabled={item.quantity <= 1}
        >
          -
        </button>
        <span className="quantity-value">{item.quantity}</span>
        <button 
          className="quantity-btn"
          onClick={() => handleQuantityChange(item.quantity + 1)}
        >
          +
        </button>
      </div>
      
      <div className="cart-item-total">
        <span className="total-price">{totalPriceInFCFA.toLocaleString()} FCFA</span>
      </div>
      
      <button 
        className="remove-btn"
        onClick={handleRemove}
        title="Supprimer du panier"
      >
        🗑️
      </button>
    </div>
  );
};

export default CartItem;