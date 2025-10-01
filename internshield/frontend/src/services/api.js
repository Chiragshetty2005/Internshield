import axios from 'axios';

// Create axios instance with base configuration
const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || 'http://localhost:5000/api',
  timeout: 30000, // 30 seconds timeout
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for adding auth tokens (if needed in future)
api.interceptors.request.use(
  (config) => {
    // Add auth token if available
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    if (error.response) {
      // Server responded with an error status
      const message = error.response.data?.error || 'An error occurred';
      throw new Error(message);
    } else if (error.request) {
      // Request was made but no response received
      throw new Error('No response from server. Please check your connection.');
    } else {
      // Something happened in setting up the request
      throw new Error('Request failed. Please try again.');
    }
  }
);

/**
 * Analyze an internship posting
 * @param {Object|FormData} data - Either JSON data or FormData for file upload
 * @param {boolean} isFileUpload - Whether the data is a file upload
 * @returns {Promise} Analysis results
 */
export const analyzeInternshipPosting = async (data, isFileUpload = false) => {
  try {
    const config = {
      headers: {},
    };

    if (isFileUpload) {
      config.headers['Content-Type'] = 'multipart/form-data';
    }

    const response = await api.post('/analyze', data, config);
    return response;
  } catch (error) {
    console.error('Error analyzing internship posting:', error);
    throw error;
  }
};

/**
 * Report a suspicious internship posting
 * @param {Object} reportData - Report information
 * @returns {Promise} Report submission result
 */
export const reportSuspiciousPosting = async (reportData) => {
  try {
    const response = await api.post('/report', reportData);
    return response;
  } catch (error) {
    console.error('Error reporting posting:', error);
    throw error;
  }
};

/**
 * Get company information
 * @param {string} companyName - Name of the company
 * @returns {Promise} Company information
 */
export const getCompanyInfo = async (companyName) => {
  try {
    const response = await api.get(`/companies/${encodeURIComponent(companyName)}`);
    return response;
  } catch (error) {
    console.error('Error fetching company info:', error);
    throw error;
  }
};

/**
 * Health check for the API
 * @returns {Promise} API health status
 */
export const healthCheck = async () => {
  try {
    const response = await axios.get(
      process.env.REACT_APP_API_URL || 'http://localhost:5000'
    );
    return response.data;
  } catch (error) {
    console.error('API health check failed:', error);
    throw error;
  }
};

// Export the axios instance for custom requests
export default api;