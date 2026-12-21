import { motion } from 'framer-motion';
import { ShoppingCart, Package, AlertCircle, Calculator } from 'lucide-react';
import { useState } from 'react';
import { useCart } from '../context/CartContext';
import { useLanguage } from '../context/LanguageContext';
import FarmCalculatorModal from './FarmCalculatorModal';

const ProductCard = ({ product, index }) => {
  const { addToCart, isInCart, getItemQuantity } = useCart();
  const { t, language } = useLanguage();
  const [showCalculator, setShowCalculator] = useState(false);

  const getStockStatus = () => {
    if (product.stock === 0) return { label: t('outOfStock'), color: 'bg-red-500', available: false };
    if (product.stock < 5) return { label: language === 'en' ? 'Low Stock' : 'कम स्टॉक', color: 'bg-yellow-500', available: true };
    return { label: t('inStock'), color: 'bg-green-500', available: true };
  };

  const stockStatus = getStockStatus();
  const inCart = isInCart(product.id);
  const cartQuantity = getItemQuantity(product.id);
  const hasCalculator = product.category === 'Seeds' && product.seed_rate_per_acre && product.pack_size_kg;

  return (
    <>
      <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
      whileHover={{ y: -8 }}
      className="group bg-white rounded-2xl overflow-hidden shadow-md hover:shadow-xl transition-all duration-300 border border-border"
    >
      {/* Image */}
      <div className="relative overflow-hidden h-48 bg-gray-100">
        <img
          src={product.image || 'https://images.unsplash.com/photo-1625246333195-78d9c38ad449?w=400'}
          alt={product.name}
          className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500"
          loading="lazy"
        />

        {/* Stock Badge */}
        <div className="absolute top-3 right-3">
          <span
            className={`${stockStatus.color} text-white text-xs px-3 py-1 rounded-full font-semibold shadow-lg`}
          >
            {stockStatus.label}
          </span>
        </div>

        {/* Category Badge */}
        <div className="absolute top-3 left-3">
          <span className="glass text-primary text-xs px-3 py-1 rounded-full font-semibold">
            {product.category}
          </span>
        </div>
      </div>

      {/* Content */}
      <div className="p-5">
        <h3 className="font-display font-bold text-lg text-dark mb-1 line-clamp-2 group-hover:text-primary transition-colors">
          {product.name}
        </h3>

        <div className="flex items-center text-sm text-secondary mb-3">
          <Package className="w-4 h-4 mr-1" />
          <span>{t('by')} {product.seller}</span>
        </div>

        {product.description && (
          <p className="text-sm text-secondary line-clamp-2 mb-3">
            {product.description}
          </p>
        )}

        {/* Stock Info */}
        <div className="flex items-center text-sm text-secondary mb-4">
          {product.stock > 0 ? (
            <>
              <Package className="w-4 h-4 mr-1" />
              <span>{product.stock} {language === 'en' ? 'units available' : 'इकाइयाँ उपलब्ध'}</span>
            </>
          ) : (
            <>
              <AlertCircle className="w-4 h-4 mr-1 text-red-500" />
              <span className="text-red-500">{t('outOfStock')}</span>
            </>
          )}
        </div>

        {/* Price & Button */}
        <div className="pt-4 border-t border-border space-y-3">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-2xl font-display font-bold text-primary">
                ₹{parseFloat(product.price).toFixed(2)}
              </p>
              <p className="text-xs text-secondary">per unit</p>
            </div>
          </div>

          <div className="flex flex-col space-y-2">
            {/* Add to Cart Button */}
            <button
              onClick={() => addToCart(product)}
              disabled={!stockStatus.available}
              className={`w-full flex items-center justify-center space-x-2 px-4 py-2.5 rounded-xl font-semibold transition-all ${
                stockStatus.available
                  ? 'bg-primary text-white hover:bg-primary/90 hover:scale-105 active:scale-95'
                  : 'bg-gray-200 text-gray-400 cursor-not-allowed'
              }`}
            >
              <ShoppingCart className="w-4 h-4" />
              <span>{inCart ? (language === 'en' ? `In Cart (${cartQuantity})` : `कार्ट में (${cartQuantity})`) : t('addToCart')}</span>
            </button>

            {/* Farm Calculator Button (Seeds only) */}
            {hasCalculator && (
              <button
                onClick={() => setShowCalculator(true)}
                className="w-full flex items-center justify-center space-x-2 px-4 py-2.5 rounded-xl font-semibold transition-all bg-blue-500 text-white hover:bg-blue-600 hover:scale-105"
              >
                <Calculator className="w-4 h-4" />
                <span className="text-sm">{language === 'en' ? 'Farm Calculator' : 'फार्म कैलकुलेटर'}</span>
              </button>
            )}
          </div>
        </div>
      </div>
    </motion.div>

      {/* Farm Calculator Modal */}
      {hasCalculator && (
        <FarmCalculatorModal
          isOpen={showCalculator}
          onClose={() => setShowCalculator(false)}
          product={product}
        />
      )}
    </>
  );
};

export default ProductCard;
