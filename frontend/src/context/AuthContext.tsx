import React, { createContext, useContext, useState, useEffect, useCallback } from 'react';
import { User } from '../types';
import { api } from '../services/api';
import { idStore } from '../utils/idStore';

interface AuthContextType {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (username: string, pass: string) => Promise<boolean>;
  register: (username: string, email: string, pass: string, fullName?: string) => Promise<boolean>;
  logout: () => void;
  setDemoUser: () => Promise<void>;
  refreshUser: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  const refreshUser = useCallback(async () => {
    idStore.clearSavedIds();
    const token = idStore.getActiveToken();
    if (!token) {
      setUser(null);
      return;
    }
    try {
      const profile = await api.getMe();
      setUser(profile);
    } catch {
      idStore.clearActiveToken();
      setUser(null);
    }
  }, []);

  useEffect(() => {
    const init = async () => {
      setIsLoading(true);
      await refreshUser();
      setIsLoading(false);
    };
    init();
  }, [refreshUser]);

  const login = async (username_or_email: string, pass: string): Promise<boolean> => {
    const res = await api.login(username_or_email, pass);
    idStore.clearSavedIds();
    idStore.setActiveToken(res.access_token);
    setUser(res.user);
    return true;
  };

  const register = async (username: string, email: string, pass: string, fullName?: string): Promise<boolean> => {
    const res = await api.register(username, email, pass, fullName);
    idStore.clearSavedIds();
    idStore.setActiveToken(res.access_token);
    setUser(res.user);
    return true;
  };

  const logout = () => {
    void api.logout();
    idStore.clearSavedIds();
    idStore.clearActiveToken();
    setUser(null);
  };

  const setDemoUser = async () => {
    const res = await api.demoLogin();
    idStore.clearSavedIds();
    idStore.setActiveToken(res.access_token);
    setUser(res.user);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        isAuthenticated: !!user,
        isLoading,
        login,
        register,
        logout,
        setDemoUser,
        refreshUser
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) throw new Error('useAuth must be used within an AuthProvider');
  return context;
};
