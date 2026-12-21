import api from './api';

export const productService = {
  /**
   * Get all products with optional filtering
   * @param {Object} params - Query parameters
   * @param {string} params.category - Category filter
   * @param {string} params.search - Search query
   */
  async getProducts(params = {}) {
    const response = await api.get('/api/products', { params });
    return response.data;
  },

  /**
   * Get a single product by ID
   * @param {number} id - Product ID
   */
  async getProductById(id) {
    const response = await api.get(`/api/products/${id}`);
    return response.data;
  },

  /**
   * Get all categories
   */
  async getCategories() {
    const response = await api.get('/api/categories');
    return response.data;
  },
};
