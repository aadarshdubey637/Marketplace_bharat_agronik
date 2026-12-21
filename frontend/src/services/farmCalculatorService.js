import api from './api';

export const farmCalculatorService = {
  /**
   * Calculate seed requirements for land area
   * @param {number} productId - Product ID
   * @param {number} landAreaAcres - Land area in acres
   */
  async calculateSeedRequirement(productId, landAreaAcres) {
    const response = await api.post('/api/farm-calculator/calculate', {
      product_id: productId,
      land_area_acres: landAreaAcres,
    });
    return response.data;
  },
};
