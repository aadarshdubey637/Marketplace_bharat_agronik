import { createContext, useContext, useState, useEffect } from 'react';

const LanguageContext = createContext();

export const useLanguage = () => {
  const context = useContext(LanguageContext);
  if (!context) {
    throw new Error('useLanguage must be used within LanguageProvider');
  }
  return context;
};

const translations = {
  en: {
    // Navbar
    home: 'Home',
    marketplace: 'Marketplace',
    orders: 'Orders',
    
    // Home Page
    welcomeTitle: 'Welcome to AgriMarket',
    welcomeSubtitle: 'Your trusted marketplace for quality agricultural products',
    shopNow: 'Shop Now',
    whyChoose: 'Why Choose AgriMarket?',
    qualityProducts: 'Quality Products',
    qualityDesc: 'Premium agricultural products from verified sellers',
    securePayment: 'Secure Payment',
    secureDesc: 'Safe and transparent transactions with GST calculation',
    fastDelivery: 'Fast Delivery',
    fastDesc: 'Quick delivery to your doorstep',
    
    // Marketplace
    allProducts: 'All Products',
    searchProducts: 'Search products...',
    allCategories: 'All Categories',
    addToCart: 'Add to Cart',
    outOfStock: 'Out of Stock',
    inStock: 'In Stock',
    by: 'by',
    
    // Cart
    shoppingCart: 'Shopping Cart',
    items: 'items',
    item: 'item',
    continueShopping: 'Continue Shopping',
    clearCart: 'Clear Cart',
    orderSummary: 'Order Summary',
    cartSubtotal: 'Cart Subtotal',
    calculateOrder: 'Calculate Order',
    calculating: 'Calculating...',
    placeOrder: 'Place Order',
    placingOrder: 'Placing Order...',
    sellerBreakdown: 'Seller-Wise Breakdown',
    sellerSubtotal: 'Seller Subtotal',
    subtotal: 'Subtotal',
    gst: 'GST',
    grandTotal: 'Grand Total',
    available: 'available',
    yourCartEmpty: 'Your cart is empty',
    startAdding: 'Start adding products to your cart to see them here',
    
    // Order History
    orderHistory: 'Order History',
    backToMarketplace: 'Back to Marketplace',
    noOrders: 'No orders yet',
    orderHistoryDesc: 'Your order history will appear here once you place your first order',
    startShopping: 'Start Shopping',
    order: 'Order',
    completed: 'Completed',
    totalAmount: 'Total Amount',
    
    // Toast Messages
    addedToCart: 'added to cart',
    maxStockReached: 'Maximum available stock',
    reached: 'reached',
    productOutOfStock: 'Product is out of stock',
    productRemoved: 'Product removed from cart',
    cartCleared: 'Cart cleared',
    onlyUnits: 'Only',
    unitsAvailable: 'units available',
    orderCalculated: 'Order summary calculated successfully',
    orderPlaced: 'Order placed successfully!',
    orderId: 'Order ID',
    failedCalculate: 'Failed to calculate order',
    failedPlace: 'Failed to place order',
    yourCartEmptyMsg: 'Your cart is empty',
  },
  hi: {
    // Navbar
    home: 'होम',
    marketplace: 'बाज़ार',
    orders: 'ऑर्डर',
    
    // Home Page
    welcomeTitle: 'एग्रीमार्केट में आपका स्वागत है',
    welcomeSubtitle: 'गुणवत्ता वाले कृषि उत्पादों के लिए आपका विश्वसनीय बाज़ार',
    shopNow: 'अभी खरीदें',
    whyChoose: 'एग्रीमार्केट क्यों चुनें?',
    qualityProducts: 'गुणवत्ता वाले उत्पाद',
    qualityDesc: 'सत्यापित विक्रेताओं से प्रीमियम कृषि उत्पाद',
    securePayment: 'सुरक्षित भुगतान',
    secureDesc: 'GST गणना के साथ सुरक्षित और पारदर्शी लेनदेन',
    fastDelivery: 'तेज़ डिलीवरी',
    fastDesc: 'आपके दरवाजे तक त्वरित डिलीवरी',
    
    // Marketplace
    allProducts: 'सभी उत्पाद',
    searchProducts: 'उत्पाद खोजें...',
    allCategories: 'सभी श्रेणियाँ',
    addToCart: 'कार्ट में जोड़ें',
    outOfStock: 'स्टॉक में नहीं',
    inStock: 'स्टॉक में',
    by: 'द्वारा',
    
    // Cart
    shoppingCart: 'शॉपिंग कार्ट',
    items: 'आइटम',
    item: 'आइटम',
    continueShopping: 'खरीदारी जारी रखें',
    clearCart: 'कार्ट खाली करें',
    orderSummary: 'ऑर्डर सारांश',
    cartSubtotal: 'कार्ट उपयोग',
    calculateOrder: 'ऑर्डर की गणना करें',
    calculating: 'गणना हो रही है...',
    placeOrder: 'ऑर्डर करें',
    placingOrder: 'ऑर्डर हो रहा है...',
    sellerBreakdown: 'विक्रेता-वार विवरण',
    sellerSubtotal: 'विक्रेता उपयोग',
    subtotal: 'उपयोग',
    gst: 'जीएसटी',
    grandTotal: 'कुल योग',
    available: 'उपलब्ध',
    yourCartEmpty: 'आपका कार्ट खाली है',
    startAdding: 'उन्हें यहां देखने के लिए अपने कार्ट में उत्पाद जोड़ना शुरू करें',
    
    // Order History
    orderHistory: 'ऑर्डर इतिहास',
    backToMarketplace: 'बाज़ार पर वापस जाएं',
    noOrders: 'अभी तक कोई ऑर्डर नहीं',
    orderHistoryDesc: 'आपका पहला ऑर्डर करने के बाद आपका ऑर्डर इतिहास यहां दिखाई देगा',
    startShopping: 'खरीदारी शुरू करें',
    order: 'ऑर्डर',
    completed: 'पूर्ण',
    totalAmount: 'कुल राशि',
    
    // Toast Messages
    addedToCart: 'कार्ट में जोड़ा गया',
    maxStockReached: 'अधिकतम उपलब्ध स्टॉक',
    reached: 'पहुंच गया',
    productOutOfStock: 'उत्पाद स्टॉक में नहीं है',
    productRemoved: 'कार्ट से उत्पाद हटा दिया गया',
    cartCleared: 'कार्ट खाली कर दिया गया',
    onlyUnits: 'केवल',
    unitsAvailable: 'इकाइयाँ उपलब्ध',
    orderCalculated: 'ऑर्डर सारांश सफलतापूर्वक गणना की गई',
    orderPlaced: 'ऑर्डर सफलतापूर्वक दिया गया!',
    orderId: 'ऑर्डर आईडी',
    failedCalculate: 'ऑर्डर की गणना विफल रही',
    failedPlace: 'ऑर्डर देना विफल रहा',
    yourCartEmptyMsg: 'आपका कार्ट खाली है',
  },
};

export const LanguageProvider = ({ children }) => {
  const [language, setLanguage] = useState(() => {
    // Load language from localStorage
    const saved = localStorage.getItem('agrimarket_language');
    return saved || 'en';
  });

  // Persist language to localStorage
  useEffect(() => {
    localStorage.setItem('agrimarket_language', language);
  }, [language]);

  const t = (key) => {
    return translations[language][key] || key;
  };

  const toggleLanguage = () => {
    setLanguage((prev) => (prev === 'en' ? 'hi' : 'en'));
  };

  const value = {
    language,
    setLanguage,
    toggleLanguage,
    t,
  };

  return <LanguageContext.Provider value={value}>{children}</LanguageContext.Provider>;
};
