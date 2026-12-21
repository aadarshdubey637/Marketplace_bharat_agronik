import api from './api';

export const orderService = {
  /**
   * Calculate order total with GST and seller grouping
   * @param {Array} items - Array of {product_id, quantity}
   */
  async calculateOrder(items) {
    const response = await api.post('/api/orders/calculate', { items });
    return response.data;
  },

  /**
   * Place an order
   * @param {Array} items - Array of {product_id, quantity}
   */
  async placeOrder(items) {
    const response = await api.post('/api/orders', { items });
    return response.data;
  },

  /**
   * Get order history
   */
  async getOrderHistory() {
    const response = await api.get('/api/orders');
    return response.data;
  },
};
