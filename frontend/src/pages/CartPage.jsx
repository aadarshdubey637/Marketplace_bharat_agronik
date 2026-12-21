import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { ShoppingBag, Plus, Minus, Trash2, ArrowLeft, Loader2, Package, TrendingUp, CheckCircle } from 'lucide-react';
import { useCart } from '../context/CartContext';
import { useLanguage } from '../context/LanguageContext';
import { orderService } from '../services/orderService';
import { toast } from 'sonner';

const CartPage = () => {
  const navigate = useNavigate();
  const { t, language } = useLanguage();
  const { cart, increaseQuantity, decreaseQuantity, removeFromCart, clearCart, getCartTotal } = useCart();
  const [orderSummary, setOrderSummary] = useState(null);
  const [calculating, setCalculating] = useState(false);
  const [placing, setPlacing] = useState(false);

  const handleCalculateOrder = async () => {
    if (cart.length === 0) {
      toast.error(t('yourCartEmptyMsg'));
      return;
    }

    setCalculating(true);
    setOrderSummary(null);

    try {
      const items = cart.map((item) => ({
        product_id: item.id,
        quantity: item.quantity,
      }));

      const result = await orderService.calculateOrder(items);
      setOrderSummary(result);
      toast.success(t('orderCalculated'));
    } catch (error) {
      toast.error(error.message || t('failedCalculate'));
      console.error('Order calculation error:', error);
    } finally {
      setCalculating(false);
    }
  };

  const handlePlaceOrder = async () => {
    if (cart.length === 0) {
      toast.error(t('yourCartEmptyMsg'));
      return;
    }

    setPlacing(true);

    try {
      const items = cart.map((item) => ({
        product_id: item.id,
        quantity: item.quantity,
      }));

      const result = await orderService.placeOrder(items);
      
      toast.success(
        <div>
          <p className="font-bold">{t('orderPlaced')}</p>
          <p className="text-sm">{t('orderId')}: #{result.order_id}</p>
        </div>
      );
      
      clearCart();
      setOrderSummary(null);
      
      // Navigate to order history after a short delay
      setTimeout(() => {
        navigate('/orders');
      }, 1500);
    } catch (error) {
      toast.error(error.message || t('failedPlace'));
      console.error('Order placement error:', error);
    } finally {
      setPlacing(false);
    }
  };

  const formatCurrency = (amount) => {
    return `₹${parseFloat(amount).toLocaleString('en-IN', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    })}`;
  };

  if (cart.length === 0) {
    return (
      <div className="min-h-screen pt-32 pb-20">
        <div className="container mx-auto px-4">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="max-w-md mx-auto text-center"
          >
            <ShoppingBag className="w-24 h-24 text-gray-300 mx-auto mb-6" />
            <h1 className="text-3xl font-display font-bold text-dark mb-4">
              {t('yourCartEmpty')}
            </h1>
            <p className="text-secondary mb-8">
              {t('startAdding')}
            </p>
            <Link
              to="/marketplace"
              className="inline-flex items-center space-x-2 bg-primary text-white px-8 py-4 rounded-xl font-semibold hover:bg-primary/90 transition-all hover:scale-105"
            >
              <ArrowLeft className="w-5 h-5" />
              <span>{t('continueShopping')}</span>
            </Link>
          </motion.div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen pt-32 pb-20">
      <div className="container mx-auto px-4">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="mb-8"
        >
          <Link
            to="/marketplace"
            className="inline-flex items-center space-x-2 text-primary hover:gap-3 transition-all mb-4"
          >
            <ArrowLeft className="w-5 h-5" />
            <span className="font-semibold">{t('continueShopping')}</span>
          </Link>
          <h1 className="text-4xl font-display font-bold text-dark">{t('shoppingCart')}</h1>
          <p className="text-secondary mt-2">{cart.length} {cart.length === 1 ? t('item') : t('items')} {language === 'en' ? 'in your cart' : 'आपके कार्ट में'}</p>
        </motion.div>

        <div className="grid lg:grid-cols-3 gap-8">
          {/* Cart Items */}
          <div className="lg:col-span-2 space-y-4">
            {cart.map((item, index) => (
              <motion.div
                key={item.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.05 }}
                className="glass rounded-2xl p-6"
              >
                <div className="flex gap-6">
                  <img
                    src={item.image || 'https://images.unsplash.com/photo-1625246333195-78d9c38ad449?w=400'}
                    alt={item.name}
                    className="w-32 h-32 object-cover rounded-xl"
                  />

                  <div className="flex-1">
                    <div className="flex justify-between items-start mb-2">
                      <div>
                        <h3 className="font-display font-bold text-xl text-dark mb-1">
                          {item.name}
                        </h3>
                        <p className="text-sm text-secondary">by {item.seller}</p>
                        <span className="inline-block mt-2 bg-primary/10 text-primary px-3 py-1 rounded-full text-xs font-semibold">
                          {item.category}
                        </span>
                      </div>

                      <button
                        onClick={() => removeFromCart(item.id)}
                        className="p-2 text-red-500 hover:bg-red-50 rounded-lg transition-colors"
                      >
                        <Trash2 className="w-5 h-5" />
                      </button>
                    </div>

                    <div className="flex items-center justify-between mt-4 pt-4 border-t border-border">
                      <div className="flex items-center space-x-4">
                        <div className="flex items-center space-x-3">
                          <button
                            onClick={() => decreaseQuantity(item.id)}
                            className="w-9 h-9 rounded-lg bg-white border-2 border-border hover:border-primary hover:bg-primary hover:text-white flex items-center justify-center transition-all"
                          >
                            <Minus className="w-4 h-4" />
                          </button>
                          <span className="w-12 text-center font-bold text-lg">
                            {item.quantity}
                          </span>
                          <button
                            onClick={() => increaseQuantity(item.id)}
                            disabled={item.quantity >= item.stock}
                            className="w-9 h-9 rounded-lg bg-primary text-white hover:bg-primary/90 disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center transition-all"
                          >
                            <Plus className="w-4 h-4" />
                          </button>
                        </div>

                        <div className="text-sm text-secondary">
                          <Package className="w-4 h-4 inline mr-1" />
                          {item.stock} {t('available')}
                        </div>
                      </div>

                      <div className="text-right">
                        <p className="text-sm text-secondary mb-1">
                          {formatCurrency(item.price)} × {item.quantity}
                        </p>
                        <p className="text-2xl font-display font-bold text-primary">
                          {formatCurrency(parseFloat(item.price) * item.quantity)}
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}

            <motion.button
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              onClick={clearCart}
              className="w-full text-red-500 hover:bg-red-50 py-3 rounded-xl font-semibold transition-colors"
            >
              {t('clearCart')}
            </motion.button>
          </div>

          {/* Order Summary */}
          <div className="lg:col-span-1">
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              className="glass rounded-2xl p-6 sticky top-32"
            >
              <h2 className="text-2xl font-display font-bold text-dark mb-6">
                {t('orderSummary')}
              </h2>

              <div className="space-y-4 mb-6">
                <div className="flex justify-between text-secondary">
                  <span>{t('cartSubtotal')}</span>
                  <span className="font-semibold">{formatCurrency(getCartTotal())}</span>
                </div>

                <div className="border-t border-border pt-4">
                  <p className="text-sm text-secondary mb-4">
                    {language === 'en' ? 'Click below to calculate final order with GST and seller grouping' : 'GST और विक्रेता समूहन के साथ अंतिम ऑर्डर की गणना करने के लिए नीचे क्लिक करें'}
                  </p>

                  <button
                    onClick={handleCalculateOrder}
                    disabled={calculating}
                    className="w-full bg-primary text-white py-4 rounded-xl font-semibold hover:bg-primary/90 transition-all hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:scale-100 flex items-center justify-center space-x-2"
                  >
                    {calculating ? (
                      <>
                        <Loader2 className="w-5 h-5 animate-spin" />
                        <span>{t('calculating')}</span>
                      </>
                    ) : (
                      <>
                        <TrendingUp className="w-5 h-5" />
                        <span>{t('calculateOrder')}</span>
                      </>
                    )}
                  </button>
                </div>
              </div>

              {/* Order Calculation Result */}
              {orderSummary && (
                <motion.div
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  className="border-t border-border pt-6 space-y-6"
                >
                  <div>
                    <h3 className="font-display font-bold text-dark mb-4">
                      {t('sellerBreakdown')}
                    </h3>
                    <div className="space-y-4">
                      {orderSummary.seller_groups.map((group, index) => (
                        <div
                          key={index}
                          className="bg-primary/5 rounded-xl p-4"
                        >
                          <p className="font-bold text-primary mb-2">{group.seller}</p>
                          <div className="space-y-1">
                            {group.items.map((item, itemIndex) => (
                              <div key={itemIndex} className="text-sm text-secondary flex justify-between">
                                <span>{item.product_name} × {item.quantity}</span>
                                <span className="font-semibold">{formatCurrency(item.total)}</span>
                              </div>
                            ))}
                          </div>
                          <div className="mt-2 pt-2 border-t border-primary/20 flex justify-between font-semibold">
                            <span>{t('sellerSubtotal')}</span>
                            <span className="text-primary">{formatCurrency(group.seller_subtotal)}</span>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>

                  <div className="space-y-3 bg-gradient-to-br from-primary/10 to-accent/20 rounded-xl p-4">
                    <div className="flex justify-between text-dark">
                      <span className="font-semibold">{t('subtotal')}</span>
                      <span className="font-bold">{formatCurrency(orderSummary.subtotal)}</span>
                    </div>

                    <div className="flex justify-between text-dark">
                      <span className="font-semibold">{t('gst')} ({orderSummary.gst_percentage}%)</span>
                      <span className="font-bold">{formatCurrency(orderSummary.gst_amount)}</span>
                    </div>

                    <div className="border-t-2 border-primary/30 pt-3 flex justify-between">
                      <span className="text-xl font-display font-bold text-dark">{t('grandTotal')}</span>
                      <span className="text-2xl font-display font-bold text-primary">
                        {formatCurrency(orderSummary.grand_total)}
                      </span>
                    </div>
                  </div>

                  <div className="text-xs text-secondary text-center">
                    {language === 'en' ? '✓ All calculations verified with backend' : '✓ सभी गणनाएं बैकएंड से सत्यापित'}
                  </div>

                  <button
                    onClick={handlePlaceOrder}
                    disabled={placing}
                    className="w-full bg-green-600 text-white py-4 rounded-xl font-semibold hover:bg-green-700 transition-all hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:hover:scale-100 flex items-center justify-center space-x-2 mt-4"
                  >
                    {placing ? (
                      <>
                        <Loader2 className="w-5 h-5 animate-spin" />
                        <span>{t('placingOrder')}</span>
                      </>
                    ) : (
                      <>
                        <CheckCircle className="w-5 h-5" />
                        <span>{t('placeOrder')}</span>
                      </>
                    )}
                  </button>
                </motion.div>
              )}
            </motion.div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default CartPage;
