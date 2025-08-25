import React from 'react';

// Logo Orange Money stylisé
export const OrangeMoneyLogo = ({ size = 48, className = '' }) => (
  <svg 
    width={size} 
    height={size} 
    viewBox="0 0 48 48" 
    className={className}
    fill="none"
  >
    {/* Cercle de fond orange */}
    
    
    {/* Lettre "O" stylisée */}
    <path 
      d="M24 12C17.373 12 12 17.373 12 24C12 30.627 17.373 36 24 36C30.627 36 36 30.627 36 24C36 17.373 30.627 12 24 12ZM24 32C19.589 32 16 28.411 16 24C16 19.589 19.589 16 24 16C28.411 16 32 19.589 32 24C32 28.411 28.411 32 24 32Z" 
      fill="white"
    />
    
    {/* Point central */}
    
    
    {/* Étoile Orange Money */}
    <path 
      d="M24 6L26.5 18H38L28.5 26L31 38L24 30L17 38L19.5 26L10 18H21.5L24 6Z" 
      fill="#FF6600"
      opacity="0.8"
    />
  </svg>
);

// Logo Wave stylisé
export const WaveLogo = ({ size = 48, className = '' }) => (
  <svg 
    width={size} 
    height={size} 
    viewBox="0 0 48 48" 
    className={className}
    fill="none"
  >
    {/* Fond bleu Wave */}
    <rect x="4" y="4" width="40" height="40" rx="8" fill="#0066CC" stroke="#0052A3" strokeWidth="2"/>
    
    {/* Vagues stylisées */}
    <path 
      d="M12 20C14 18 16 18 18 20C20 22 22 22 24 20C26 18 28 18 30 20C32 22 34 22 36 20" 
      stroke="white" 
      strokeWidth="3" 
      strokeLinecap="round"
    />
    
    <path 
      d="M12 28C14 26 16 26 18 28C20 30 22 30 24 28C26 26 28 26 30 28C32 30 34 30 36 28" 
      stroke="white" 
      strokeWidth="3" 
      strokeLinecap="round"
    />
    
    {/* Point central */}
    <circle cx="24" cy="24" r="3" fill="white"/>
  </svg>
);

// Icône paiement à la livraison
export const CashDeliveryIcon = ({ size = 48, className = '' }) => (
  <svg 
    width={size} 
    height={size} 
    viewBox="0 0 48 48" 
    className={className}
    fill="none"
  >
    {/* Fond vert */}
    <rect x="4" y="4" width="40" height="40" rx="8" fill="#27AE60" stroke="#229954" strokeWidth="2"/>
    
    {/* Billets stylisés */}
    <rect x="12" y="16" width="24" height="16" rx="2" fill="white" stroke="#27AE60" strokeWidth="1"/>
    <rect x="14" y="18" width="20" height="2" rx="1" fill="#27AE60"/>
    <rect x="14" y="22" width="16" height="2" rx="1" fill="#27AE60"/>
    <rect x="14" y="26" width="18" height="2" rx="1" fill="#27AE60"/>
    
    {/* Icône de livraison */}
    <circle cx="20" cy="32" r="2" fill="#27AE60"/>
    <circle cx="28" cy="32" r="2" fill="#27AE60"/>
    <path d="M18 32H30" stroke="#27AE60" strokeWidth="2" strokeLinecap="round"/>
  </svg>
);

// Icône carte bancaire
export const CardIcon = ({ size = 48, className = '' }) => (
  <svg 
    width={size} 
    height={size} 
    viewBox="0 0 48 48" 
    className={className}
    fill="none"
  >
    {/* Fond de la carte */}
    <rect x="6" y="12" width="36" height="24" rx="4" fill="#34495E" stroke="#2C3E50" strokeWidth="2"/>
    
    {/* Bande magnétique */}
    <rect x="8" y="20" width="32" height="4" rx="1" fill="#95A5A6"/>
    
    {/* Chip de la carte */}
    <rect x="8" y="26" width="8" height="6" rx="1" fill="#F39C12"/>
    
    {/* Numéros de la carte */}
    <rect x="18" y="26" width="2" height="2" rx="1" fill="white"/>
    <rect x="22" y="26" width="2" height="2" rx="1" fill="white"/>
    <rect x="26" y="26" width="2" height="2" rx="1" fill="white"/>
    <rect x="30" y="26" width="2" height="2" rx="1" fill="white"/>
    
    {/* Logo Visa/Mastercard stylisé */}
    <circle cx="38" cy="18" r="3" fill="#E74C3C"/>
    <circle cx="42" cy="18" r="3" fill="#3498DB"/>
  </svg>
);

// Icône Moov Money
export const MoovMoneyIcon = ({ size = 48, className = '' }) => (
  <svg 
    width={size} 
    height={size} 
    viewBox="0 0 48 48" 
    className={className}
    fill="none"
  >
    {/* Fond rouge Moov */}
    <rect x="4" y="4" width="40" height="40" rx="8" fill="#E74C3C" stroke="#C0392B" strokeWidth="2"/>
    
    {/* Lettre "M" stylisée */}
    <path 
      d="M16 32V16L22 24L28 16L34 24L40 16V32H36V26L28 34L20 26L16 34V32Z" 
      fill="white"
    />
    
    {/* Point central */}
    <circle cx="24" cy="24" r="3" fill="white"/>
  </svg>
);

// Composant principal pour afficher le logo approprié
export const PaymentMethodLogo = ({ method, size = 48, className = '' }) => {
  switch (method) {
    case 'orange_money':
      return <OrangeMoneyLogo size={size} className={className} />;
    case 'wave':
      return <WaveLogo size={size} className={className} />;
    case 'moov_money':
      return <MoovMoneyIcon size={size} className={className} />;
    case 'card':
      return <CardIcon size={size} className={className} />;
    case 'cash_on_delivery':
      return <CashDeliveryIcon size={size} className={className} />;
    default:
      return <CashDeliveryIcon size={size} className={className} />;
  }
};

export default PaymentMethodLogo;

