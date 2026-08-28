import { create } from "zustand";

interface TableReservationEngineState {
  items: any[];
  selectedItem: any | null;
  isLoading: boolean;
  error: string | null;
  searchFilter: string;
  categoryFilter: string;
  setItems: (items: any[]) => void;
  selectItem: (item: any | null) => void;
  setSearchFilter: (query: string) => void;
  setCategoryFilter: (category: string) => void;
  addItem: (item: any) => void;
  updateItem: (id: string, updates: Partial<any>) => void;
  removeItem: (id: string) => void;
  fetchItems: (organizationId: string) => Promise<void>;
}

export const useTableReservationEngineStore = create<TableReservationEngineState>((set, get) => ({
  items: [],
  selectedItem: null,
  isLoading: false,
  error: null,
  searchFilter: "",
  categoryFilter: "ALL",

  setItems: (items) => set({ items }),
  selectItem: (item) => set({ selectedItem: item }),
  setSearchFilter: (searchFilter) => set({ searchFilter }),
  setCategoryFilter: (categoryFilter) => set({ categoryFilter }),

  addItem: (item) => set((state) => ({ items: [item, ...state.items] })),

  updateItem: (id, updates) =>
    set((state) => ({
      items: state.items.map((item) => (item.id === id ? { ...item, ...updates } : item)),
    })),

  removeItem: (id) =>
    set((state) => ({
      items: state.items.filter((item) => item.id !== id),
    })),

  fetchItems: async (organizationId: string) => {
    set({ isLoading: true, error: null });
    try {
      // API integration call
      set({ isLoading: false });
    } catch (err: any) {
      set({ error: err.message || "Failed to fetch Table Reservation & Guest Seating items", isLoading: false });
    }
  },
}));
