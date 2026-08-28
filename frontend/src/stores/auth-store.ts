import { create } from "zustand";
import { User } from "../types/auth";
import { apiClient } from "../lib/api-client";

interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  activeBranchId: string | null;
  isLoading: boolean;
  setUser: (user: User | null) => void;
  setActiveBranchId: (branchId: string) => void;
  login: (email: string, pass: string) => Promise<void>;
  logout: () => void;
  fetchProfile: () => Promise<void>;
}

export const useAuthStore = create<AuthState>((set, get) => ({
  user: null,
  isAuthenticated: false,
  activeBranchId: typeof window !== "undefined" ? localStorage.getItem("active_branch_id") : null,
  isLoading: true,

  setUser: (user) => set({ user, isAuthenticated: !!user }),

  setActiveBranchId: (branchId) => {
    if (typeof window !== "undefined") {
      localStorage.setItem("active_branch_id", branchId);
    }
    set({ activeBranchId: branchId });
  },

  login: async (email, password) => {
    const response = await apiClient.post("/auth/login", { email, password });
    const { access_token, refresh_token, user } = response.data;

    localStorage.setItem("access_token", access_token);
    localStorage.setItem("refresh_token", refresh_token);
    if (user.default_branch_id) {
      localStorage.setItem("active_branch_id", user.default_branch_id);
    }

    set({
      user,
      isAuthenticated: true,
      activeBranchId: user.default_branch_id || null,
      isLoading: false,
    });
  },

  logout: () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    localStorage.removeItem("active_branch_id");
    set({ user: null, isAuthenticated: false, activeBranchId: null, isLoading: false });
  },

  fetchProfile: async () => {
    try {
      const token = typeof window !== "undefined" ? localStorage.getItem("access_token") : null;
      if (!token) {
        set({ user: null, isAuthenticated: false, isLoading: false });
        return;
      }
      const response = await apiClient.get("/auth/me");
      set({ user: response.data, isAuthenticated: true, isLoading: false });
    } catch (err) {
      set({ user: null, isAuthenticated: false, isLoading: false });
    }
  },
}));
