import { createContext, useContext, useState, useEffect } from 'react';
import { toast } from 'sonner';

const CartContext = createContext();

export const useCart = () => {
  const context = useContext(CartContext);
  if (!context) {
    throw new Error('useCart must be used within CartProvider');
  }
  return context;
};

export const CartProvider = ({ children }) => {
  const [cart, setCart] = useState(() => {
    // Load cart from localStorage
    const savedCart = localStorage.getItem('agrimarket_cart');
    return savedCart ? JSON.parse(savedCart) : [];
  });

  // Persist cart to localStorage
  useEffect(() => {
    localStorage.setItem('agrimarket_cart', JSON.stringify(cart));
  }, [cart]);

  const addToCart = (product) => {
    const lang = localStorage.getItem('agrimarket_language') || 'en';
    
    setCart((prevCart) => {
      const existingItem = prevCart.find((item) => item.id === product.id);

      if (existingItem) {
        // Check stock limit
        if (existingItem.quantity >= product.stock) {
          toast.error(lang === 'en' ? `Maximum available stock (${product.stock}) reached` : `अधिकतम उपलब्ध स्टॉक (${product.stock}) पहुंच गया`);
          return prevCart;
        }

        toast.success(lang === 'en' ? 'Quantity updated in cart' : 'कार्ट में मात्रा अपडेट की गई');
        return prevCart.map((item) =>
          item.id === product.id
            ? { ...item, quantity: item.quantity + 1 }
            : item
        );
      } else {
        if (product.stock === 0) {
          toast.error(lang === 'en' ? 'Product is out of stock' : 'उत्पाद स्टॉक में नहीं है');
          return prevCart;
        }

        toast.success(lang === 'en' ? `${product.name} added to cart` : `${product.name} कार्ट में जोड़ा गया`);
        return [...prevCart, { ...product, quantity: 1 }];
      }
    });
  };

  const removeFromCart = (productId) => {
    const lang = localStorage.getItem('agrimarket_language') || 'en';
    setCart((prevCart) => prevCart.filter((item) => item.id !== productId));
    toast.success(lang === 'en' ? 'Product removed from cart' : 'कार्ट से उत्पाद हटा दिया गया');
  };

  const updateQuantity = (productId, newQuantity) => {
    const lang = localStorage.getItem('agrimarket_language') || 'en';
    if (newQuantity < 1) {
      removeFromCart(productId);
      return;
    }

    setCart((prevCart) =>
      prevCart.map((item) => {
        if (item.id === productId) {
          if (newQuantity > item.stock) {
            toast.error(lang === 'en' ? `Only ${item.stock} units available` : `केवल ${item.stock} इकाइयाँ उपलब्ध`);
            return item;
          }
          return { ...item, quantity: newQuantity };
        }
        return item;
      })
    );
  };

  const increaseQuantity = (productId) => {
    const lang = localStorage.getItem('agrimarket_language') || 'en';
    const item = cart.find((i) => i.id === productId);
    if (item) {
      if (item.quantity >= item.stock) {
        toast.error(lang === 'en' ? `Maximum available stock (${item.stock}) reached` : `अधिकतम उपलब्ध स्टॉक (${item.stock}) पहुंच गया`);
        return;
      }
      updateQuantity(productId, item.quantity + 1);
    }
  };

  const decreaseQuantity = (productId) => {
    const item = cart.find((i) => i.id === productId);
    if (item) {
      updateQuantity(productId, item.quantity - 1);
    }
  };

  const clearCart = () => {
    const lang = localStorage.getItem('agrimarket_language') || 'en';
    setCart([]);
    toast.success(lang === 'en' ? 'Cart cleared' : 'कार्ट खाली कर दिया गया');
  };

  const getTotalItems = () => {
    return cart.reduce((total, item) => total + item.quantity, 0);
  };

  const getCartTotal = () => {
    return cart.reduce((total, item) => total + parseFloat(item.price) * item.quantity, 0);
  };

  const isInCart = (productId) => {
    return cart.some((item) => item.id === productId);
  };

  const getItemQuantity = (productId) => {
    const item = cart.find((i) => i.id === productId);
    return item ? item.quantity : 0;
  };

  const value = {
    cart,
    addToCart,
    removeFromCart,
    updateQuantity,
    increaseQuantity,
    decreaseQuantity,
    clearCart,
    getTotalItems,
    getCartTotal,
    isInCart,
    getItemQuantity,
  };

  return <CartContext.Provider value={value}>{children}</CartContext.Provider>;
};
