import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Package, Calendar, ShoppingBag, ArrowLeft, Loader2 } from 'lucide-react';
import { orderService } from '../services/orderService';
import { useLanguage } from '../context/LanguageContext';
import { toast } from 'sonner';

const OrderHistoryPage = () => {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const { t, language } = useLanguage();

  useEffect(() => {
    fetchOrders();
  }, []);

  const fetchOrders = async () => {
    try {
      const data = await orderService.getOrderHistory();
      setOrders(data);
    } catch (error) {
      toast.error(language === 'en' ? 'Failed to load order history' : 'ऑर्डर इतिहास लोड विफल');
      console.error('Error fetching orders:', error);
    } finally {
      setLoading(false);
    }
  };

  const formatCurrency = (amount) => {
    return `₹${parseFloat(amount).toLocaleString('en-IN', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    })}`;
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleString('en-IN', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  if (loading) {
    return (
      <div className="min-h-screen pt-32 pb-20 flex items-center justify-center">
        <Loader2 className="w-12 h-12 text-primary animate-spin" />
      </div>
    );
  }

  if (orders.length === 0) {
    return (
      <div className="min-h-screen pt-32 pb-20">
        <div className="container mx-auto px-4">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="max-w-md mx-auto text-center"
          >
            <Package className="w-24 h-24 text-gray-300 mx-auto mb-6" />
            <h1 className="text-3xl font-display font-bold text-dark mb-4">
              {t('noOrders')}
            </h1>
            <p className="text-secondary mb-8">
              {t('orderHistoryDesc')}
            </p>
            <Link
              to="/marketplace"
              className="inline-flex items-center space-x-2 bg-primary text-white px-8 py-4 rounded-xl font-semibold hover:bg-primary/90 transition-all hover:scale-105"
            >
              <ShoppingBag className="w-5 h-5" />
              <span>{t('startShopping')}</span>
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
            <span className="font-semibold">{t('backToMarketplace')}</span>
          </Link>
          <h1 className="text-4xl font-display font-bold text-dark">{t('orderHistory')}</h1>
          <p className="text-secondary mt-2">{orders.length} {orders.length === 1 ? language === 'en' ? 'order' : 'ऑर्डर' : language === 'en' ? 'orders' : 'ऑर्डर'}</p>
        </motion.div>

        {/* Orders List */}
        <div className="space-y-6">
          {orders.map((order, index) => (
            <motion.div
              key={order.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              className="glass rounded-2xl p-6"
            >
              {/* Order Header */}
              <div className="flex flex-col sm:flex-row sm:items-center justify-between mb-6 pb-4 border-b border-border">
                <div>
                  <div className="flex items-center space-x-3 mb-2">
                    <span className="text-2xl font-display font-bold text-primary">
                      {t('order')} #{order.id}
                    </span>
                    <span className="bg-green-100 text-green-700 px-3 py-1 rounded-full text-sm font-semibold">
                      {t('completed')}
                    </span>
                  </div>
                  <div className="flex items-center text-secondary text-sm">
                    <Calendar className="w-4 h-4 mr-2" />
                    {formatDate(order.created_at)}
                  </div>
                </div>
                <div className="mt-4 sm:mt-0 text-left sm:text-right">
                  <p className="text-sm text-secondary mb-1">{t('totalAmount')}</p>
                  <p className="text-3xl font-display font-bold text-primary">
                    {formatCurrency(order.grand_total)}
                  </p>
                </div>
              </div>

              {/* Order Items */}
              <div className="space-y-4 mb-6">
                <h3 className="font-display font-bold text-dark text-lg">{language === 'en' ? 'Items' : 'आइटम'}</h3>
                {order.items.map((item) => (
                  <div
                    key={item.id}
                    className="flex items-center justify-between bg-white/50 rounded-xl p-4"
                  >
                    <div className="flex-1">
                      <h4 className="font-semibold text-dark">{item.product_name}</h4>
                      <div className="flex items-center space-x-4 mt-1">
                        <span className="text-sm text-secondary">by {item.seller}</span>
                        <span className="text-xs bg-primary/10 text-primary px-2 py-1 rounded-full">
                          {item.category}
                        </span>
                      </div>
                    </div>
                    <div className="text-right">
                      <p className="text-sm text-secondary">
                        {formatCurrency(item.unit_price)} × {item.quantity}
                      </p>
                      <p className="font-bold text-primary">
                        {formatCurrency(item.total)}
                      </p>
                    </div>
                  </div>
                ))}
              </div>

              {/* Order Summary */}
              <div className="bg-gradient-to-br from-primary/10 to-accent/20 rounded-xl p-4 space-y-2">
                <div className="flex justify-between text-dark">
                  <span>{t('subtotal')}</span>
                  <span className="font-semibold">{formatCurrency(order.subtotal)}</span>
                </div>
                <div className="flex justify-between text-dark">
                  <span>{t('gst')} ({order.gst_percentage}%)</span>
                  <span className="font-semibold">{formatCurrency(order.gst_amount)}</span>
                </div>
                <div className="border-t-2 border-primary/30 pt-2 flex justify-between">
                  <span className="font-display font-bold text-dark text-lg">{t('grandTotal')}</span>
                  <span className="font-display font-bold text-primary text-xl">
                    {formatCurrency(order.grand_total)}
                  </span>
                </div>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default OrderHistoryPage;
