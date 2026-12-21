import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { X, Calculator, AlertTriangle, CheckCircle, Loader2, ShoppingCart } from 'lucide-react';
import { farmCalculatorService } from '../services/farmCalculatorService';
import { useCart } from '../context/CartContext';
import { useLanguage } from '../context/LanguageContext';
import { toast } from 'sonner';

const FarmCalculatorModal = ({ isOpen, onClose, product }) => {
  const [landArea, setLandArea] = useState('');
  const [calculating, setCalculating] = useState(false);
  const [result, setResult] = useState(null);
  const { addToCart } = useCart();
  const { language } = useLanguage();

  const handleCalculate = async () => {
    if (!landArea || parseFloat(landArea) <= 0) {
      toast.error(language === 'en' ? 'Please enter valid land area' : 'कृपया मान्य भूमि क्षेत्र दर्ज करें');
      return;
    }

    setCalculating(true);
    setResult(null);

    try {
      const data = await farmCalculatorService.calculateSeedRequirement(
        product.id,
        parseFloat(landArea)
      );
      setResult(data);
    } catch (error) {
      toast.error(error.message || (language === 'en' ? 'Calculation failed' : 'गणना विफल रही'));
      console.error('Calculator error:', error);
    } finally {
      setCalculating(false);
    }
  };

  const handleAddToCart = () => {
    if (!result) return;

    const packsToAdd = result.stock_sufficient ? result.number_of_packs : result.max_packs_available;
    
    // Add packs one by one
    for (let i = 0; i < packsToAdd; i++) {
      addToCart(product);
    }

    toast.success(
      language === 'en' 
        ? `Added ${packsToAdd} packs to cart` 
        : `${packsToAdd} पैक कार्ट में जोड़े गए`
    );
    
    onClose();
    setLandArea('');
    setResult(null);
  };

  const formatCurrency = (amount) => {
    return `₹${parseFloat(amount).toLocaleString('en-IN', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    })}`;
  };

  if (!isOpen) return null;

  return (
    <AnimatePresence>
      <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
        {/* Backdrop */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          onClick={onClose}
          className="absolute inset-0 bg-black/50 backdrop-blur-sm"
        />

        {/* Modal */}
        <motion.div
          initial={{ opacity: 0, scale: 0.95, y: 20 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          exit={{ opacity: 0, scale: 0.95, y: 20 }}
          className="relative bg-white rounded-2xl shadow-2xl max-w-2xl w-full max-h-[90vh] overflow-y-auto"
        >
          {/* Header */}
          <div className="sticky top-0 bg-white border-b border-border p-6 flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="bg-primary/10 rounded-xl p-2">
                <Calculator className="w-6 h-6 text-primary" />
              </div>
              <div>
                <h2 className="text-2xl font-display font-bold text-dark">
                  {language === 'en' ? 'Farm Calculator' : 'फार्म कैलकुलेटर'}
                </h2>
                <p className="text-sm text-secondary">{product.name}</p>
              </div>
            </div>
            <button
              onClick={onClose}
              className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
            >
              <X className="w-6 h-6 text-secondary" />
            </button>
          </div>

          {/* Content */}
          <div className="p-6 space-y-6">
            {/* Input Section */}
            <div className="glass rounded-xl p-6">
              <label className="block text-sm font-semibold text-dark mb-2">
                {language === 'en' ? 'Enter Land Area (acres)' : 'भूमि क्षेत्र दर्ज करें (एकड़)'}
              </label>
              <div className="flex space-x-3">
                <input
                  type="number"
                  value={landArea}
                  onChange={(e) => setLandArea(e.target.value)}
                  placeholder={language === 'en' ? 'e.g., 2.5' : 'उदा. 2.5'}
                  step="0.1"
                  min="0"
                  className="flex-1 px-4 py-3 border-2 border-border rounded-xl focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-primary"
                />
                <button
                  onClick={handleCalculate}
                  disabled={calculating}
                  className="px-6 py-3 bg-primary text-white rounded-xl font-semibold hover:bg-primary/90 transition-all disabled:opacity-50 flex items-center space-x-2"
                >
                  {calculating ? (
                    <>
                      <Loader2 className="w-5 h-5 animate-spin" />
                      <span>{language === 'en' ? 'Calculating...' : 'गणना हो रही है...'}</span>
                    </>
                  ) : (
                    <>
                      <Calculator className="w-5 h-5" />
                      <span>{language === 'en' ? 'Calculate' : 'गणना करें'}</span>
                    </>
                  )}
                </button>
              </div>
            </div>

            {/* Results */}
            {result && (
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="space-y-4"
              >
                {/* Requirements */}
                <div className="glass rounded-xl p-6">
                  <h3 className="font-display font-bold text-dark mb-4">
                    {language === 'en' ? 'Seed Requirements' : 'बीज आवश्यकताएं'}
                  </h3>
                  <div className="space-y-3">
                    <div className="flex justify-between">
                      <span className="text-secondary">{language === 'en' ? 'Land Area' : 'भूमि क्षेत्र'}:</span>
                      <span className="font-semibold text-dark">{result.land_area_acres} {language === 'en' ? 'acres' : 'एकड़'}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-secondary">{language === 'en' ? 'Seed Rate' : 'बीज दर'}:</span>
                      <span className="font-semibold text-dark">{result.seed_rate_per_acre} kg/{language === 'en' ? 'acre' : 'एकड़'} (SAMPLE)</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-secondary">{language === 'en' ? 'Required Quantity' : 'आवश्यक मात्रा'}:</span>
                      <span className="font-semibold text-primary">{result.required_quantity_kg} kg</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-secondary">{language === 'en' ? 'Pack Size' : 'पैक का आकार'}:</span>
                      <span className="font-semibold text-dark">{result.pack_size_kg} kg (SAMPLE)</span>
                    </div>
                    <div className="border-t border-border pt-3 flex justify-between">
                      <span className="font-bold text-dark">{language === 'en' ? 'Packs Needed' : 'पैक की आवश्यकता'}:</span>
                      <span className="text-xl font-display font-bold text-primary">{result.number_of_packs} {language === 'en' ? 'packs' : 'पैक'}</span>
                    </div>
                  </div>
                </div>

                {/* Cost Breakdown */}
                <div className="glass rounded-xl p-6">
                  <h3 className="font-display font-bold text-dark mb-4">
                    {language === 'en' ? 'Cost Breakdown' : 'लागत विवरण'}
                  </h3>
                  <div className="space-y-3">
                    <div className="flex justify-between">
                      <span className="text-secondary">{language === 'en' ? 'Price per pack' : 'प्रति पैक कीमत'}:</span>
                      <span className="font-semibold text-dark">{formatCurrency(result.price_per_pack)}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-secondary">{language === 'en' ? 'Subtotal' : 'उपयोग'} ({result.number_of_packs} × {formatCurrency(result.price_per_pack)}):</span>
                      <span className="font-semibold text-dark">{formatCurrency(result.subtotal)}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-secondary">GST (18%):</span>
                      <span className="font-semibold text-dark">{formatCurrency(result.gst_amount)}</span>
                    </div>
                    <div className="border-t-2 border-primary/30 pt-3 flex justify-between">
                      <span className="text-xl font-display font-bold text-dark">{language === 'en' ? 'Total Cost' : 'कुल लागत'}:</span>
                      <span className="text-2xl font-display font-bold text-primary">{formatCurrency(result.total_cost)}</span>
                    </div>
                  </div>
                </div>

                {/* Stock Status */}
                <div className={`rounded-xl p-4 flex items-start space-x-3 ${
                  result.stock_sufficient ? 'bg-green-50 border-2 border-green-200' : 'bg-yellow-50 border-2 border-yellow-200'
                }`}>
                  {result.stock_sufficient ? (
                    <CheckCircle className="w-6 h-6 text-green-600 flex-shrink-0 mt-0.5" />
                  ) : (
                    <AlertTriangle className="w-6 h-6 text-yellow-600 flex-shrink-0 mt-0.5" />
                  )}
                  <div className="flex-1">
                    <p className={`font-semibold ${result.stock_sufficient ? 'text-green-800' : 'text-yellow-800'}`}>
                      {result.stock_sufficient 
                        ? (language === 'en' ? 'Stock Available ✓' : 'स्टॉक उपलब्ध ✓')
                        : (language === 'en' ? 'Limited Stock' : 'सीमित स्टॉक')}
                    </p>
                    <p className="text-sm text-secondary mt-1">
                      {result.stock_sufficient
                        ? (language === 'en' 
                            ? `All ${result.number_of_packs} packs are available in stock`
                            : `सभी ${result.number_of_packs} पैक स्टॉक में उपलब्ध हैं`)
                        : (language === 'en'
                            ? `Only ${result.max_packs_available} out of ${result.number_of_packs} packs available`
                            : `केवल ${result.max_packs_available}/${result.number_of_packs} पैक उपलब्ध हैं`)}
                    </p>
                  </div>
                </div>

                {/* Add to Cart Button */}
                <button
                  onClick={handleAddToCart}
                  disabled={result.available_stock === 0}
                  className="w-full bg-green-600 text-white py-4 rounded-xl font-semibold hover:bg-green-700 transition-all hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
                >
                  <ShoppingCart className="w-5 h-5" />
                  <span>
                    {result.stock_sufficient
                      ? (language === 'en' ? `Add ${result.number_of_packs} Packs to Cart` : `${result.number_of_packs} पैक कार्ट में जोड़ें`)
                      : (language === 'en' ? `Add ${result.max_packs_available} Available Packs` : `${result.max_packs_available} उपलब्ध पैक जोड़ें`)}
                  </span>
                </button>

                {/* Disclaimer */}
                <div className="bg-blue-50 border border-blue-200 rounded-xl p-4">
                  <p className="text-sm text-blue-800">
                    <strong>{language === 'en' ? '⚠️ Important:' : '⚠️ महत्वपूर्ण:'}</strong>{' '}
                    {language === 'en' 
                      ? 'Estimate only, confirm with a local agriculture expert. Seed rates and pack sizes are SAMPLE values.'
                      : 'केवल अनुमान, स्थानीय कृषि विशेषज्ञ से पुष्टि करें। बीज दर और पैक आकार नमूना मूल्य हैं।'}
                  </p>
                </div>
              </motion.div>
            )}
          </div>
        </motion.div>
      </div>
    </AnimatePresence>
  );
};

export default FarmCalculatorModal;
