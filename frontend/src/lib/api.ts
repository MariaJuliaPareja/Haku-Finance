import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Tipos
export interface Sale {
  user_id: string;
  amount: number;
  method: 'cash' | 'yape';
}

export interface ScoreResponse {
  score: number;
  fraud_risk: number;
  total_sales: number;
  avg_amount: number;
  yape_ratio: number;
  days_active: number;
  message: string;
}

export interface LoanResponse {
  eligible: boolean;
  max_amount: number;
  score: number;
  message: string;
}

// Funciones API
export const registerSale = async (sale: Sale) => {
  const response = await api.post('/api/register-sale', sale);
  return response.data;
};

export const getScore = async (userId: string): Promise<ScoreResponse> => {
  const response = await api.get(`/api/score/${userId}`);
  return response.data;
};

export const publishScore = async (userId: string, walletAddress: string) => {
  const response = await api.post('/api/publish-score', {
    user_id: userId,
    wallet_address: walletAddress,
  });
  return response.data;
};

export const checkLoan = async (walletAddress: string): Promise<LoanResponse> => {
  const response = await api.get(`/api/check-loan/${walletAddress}`);
  return response.data;
};

export const getOnChainScore = async (walletAddress: string) => {
  const response = await api.get(`/api/onchain-score/${walletAddress}`);
  return response.data;
};

export const getSales = async (userId: string) => {
  const response = await api.get(`/api/sales/${userId}`);
  return response.data;
};