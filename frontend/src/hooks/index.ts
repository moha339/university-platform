import { useAuthStore, useLanguageStore } from '@/lib/store';
import { useCallback } from 'react';
import apiClient from '@/lib/api-client';

/**
 * Hook for authentication operations
 */
export const useAuth = () => {
  const { user, setUser, setLoading, setError, logout } = useAuthStore();

  const login = useCallback(async (email: string, password: string) => {
    setLoading(true);
    try {
      const response = await apiClient.post('/auth/login/', { email, password });
      if (response.data.success) {
        localStorage.setItem('access_token', response.data.data.access_token);
        localStorage.setItem('refresh_token', response.data.data.refresh_token);
        setUser(response.data.data.user);
        return true;
      }
    } catch (error: any) {
      setError(error.response?.data?.message || 'Login failed');
      return false;
    } finally {
      setLoading(false);
    }
  }, [setUser, setLoading, setError]);

  const register = useCallback(async (email: string, firstName: string, lastName: string, password: string) => {
    setLoading(true);
    try {
      const response = await apiClient.post('/auth/register/', {
        email,
        first_name: firstName,
        last_name: lastName,
        password,
      });
      if (response.data.success) {
        return true;
      }
    } catch (error: any) {
      setError(error.response?.data?.message || 'Registration failed');
      return false;
    } finally {
      setLoading(false);
    }
  }, [setLoading, setError]);

  const fetchProfile = useCallback(async () => {
    try {
      const response = await apiClient.get('/auth/user/profile/');
      if (response.data.success) {
        setUser(response.data.data);
      }
    } catch (error) {
      console.error('Failed to fetch profile:', error);
    }
  }, [setUser]);

  return { user, login, register, logout, fetchProfile };
};

/**
 * Hook for language/i18n operations
 */
export const useLanguage = () => {
  const { language, setLanguage, isRTL } = useLanguageStore();

  return { language, setLanguage, isRTL: isRTL() };
};

/**
 * Hook for API calls with loading/error states
 */
export const useAPI = () => {
  const { setLoading, setError } = useAuthStore();

  const get = useCallback(async (url: string) => {
    setLoading(true);
    try {
      const response = await apiClient.get(url);
      setError(null);
      return response.data;
    } catch (error: any) {
      const errorMsg = error.response?.data?.message || 'An error occurred';
      setError(errorMsg);
      throw error;
    } finally {
      setLoading(false);
    }
  }, [setLoading, setError]);

  const post = useCallback(async (url: string, data: any) => {
    setLoading(true);
    try {
      const response = await apiClient.post(url, data);
      setError(null);
      return response.data;
    } catch (error: any) {
      const errorMsg = error.response?.data?.message || 'An error occurred';
      setError(errorMsg);
      throw error;
    } finally {
      setLoading(false);
    }
  }, [setLoading, setError]);

  return { get, post };
};
