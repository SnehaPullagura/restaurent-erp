"use client";

import React, { useState } from "react";
import { Plus, Search, Sparkles, Utensils, Flame, Leaf, Wheat, Tag, Edit3, MoreVertical } from "lucide-react";

interface MenuItemCard {
  id: string;
  category: string;
  name: string;
  code: string;
  description: string;
  price: number;
  prepTime: number;
  isVeg: boolean;
  isSpicy: boolean;
  isGlutenFree: boolean;
  isAvailable: boolean;
  foodCostPct: number;
}

const mockMenuItems: MenuItemCard[] = [
  {
    id: "1",
    category: "Main Course",
    name: "Murgh Makhani (Butter Chicken)",
    code: "MC-01",
    description: "Tender chicken cooked in rich creamy tomato and butter gravy with aromatic spices.",
    price: 420.0,
    prepTime: 18,
    isVeg: false,
    isSpicy: true,
    isGlutenFree: true,
    isAvailable: true,
    foodCostPct: 26.5,
  },
  {
    id: "2",
    category: "Main Course",
    name: "Paneer Butter Masala",
    code: "MC-02",
    description: "Cottage cheese simmered in satin smooth butter tomato curry.",
    price: 360.0,
    prepTime: 15,
    isVeg: true,
    isSpicy: false,
    isGlutenFree: true,
    isAvailable: true,
    foodCostPct: 24.2,
  },
  {
    id: "3",
    category: "Biryani & Rice",
    name: "Dum Gosht Biryani",
    code: "BR-01",
    description: "Layered basmati rice with fragrant marinated lamb and saffron essence.",
    price: 520.0,
    prepTime: 20,
    isVeg: false,
    isSpicy: true,
    isGlutenFree: true,
    isAvailable: true,
    foodCostPct: 29.8,
  },
  {
    id: "4",
    category: "Starters & Appetizers",
    name: "Tandoori Chicken Tikka",
    code: "ST-01",
    description: "Chargrilled spiced chicken fillets served with mint chutney.",
    price: 340.0,
    prepTime: 12,
    isVeg: false,
    isSpicy: true,
    isGlutenFree: true,
    isAvailable: true,
    foodCostPct: 22.1,
  },
  {
    id: "5",
    category: "Breads",
    name: "Garlic Butter Naan",
    code: "BR-02",
    description: "Traditional clay-oven leavened bread brushed with garlic and butter.",
    price: 85.0,
    prepTime: 5,
    isVeg: true,
    isSpicy: false,
    isGlutenFree: false,
    isAvailable: true,
    foodCostPct: 14.8,
  },
];

export default function MenuPage() {
  const [items, setItems] = useState<MenuItemCard[]>(mockMenuItems);
  const [selectedCategory, setSelectedCategory] = useState<string>("ALL");
  const [searchQuery, setSearchQuery] = useState("");

  const categories = ["ALL", "Starters & Appetizers", "Main Course", "Biryani & Rice", "Breads", "Desserts", "Beverages"];

  const filteredItems = items.filter((item) => {
    if (selectedCategory !== "ALL" && item.category !== selectedCategory) return false;
    if (searchQuery && !item.name.toLowerCase().includes(searchQuery.toLowerCase()) && !item.code.toLowerCase().includes(searchQuery.toLowerCase())) {
      return false;
    }
    return true;
  });

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Menu Catalog & Modifiers</h1>
          <p className="text-sm text-slate-500">Manage categories, dishes, modifiers, allergen tags, and recipe links.</p>
        </div>
        <div className="flex items-center space-x-3">
          <button className="inline-flex items-center space-x-2 rounded-lg bg-orange-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-orange-500 transition-colors">
            <Plus className="h-4 w-4" />
            <span>Create Dish Item</span>
          </button>
        </div>
      </div>

      {/* Filter and Search Bar */}
      <div className="flex flex-col md:flex-row items-center justify-between gap-4 rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
        {/* Category Pills */}
        <div className="flex flex-wrap items-center gap-2">
          {categories.map((cat) => (
            <button
              key={cat}
              onClick={() => setSelectedCategory(cat)}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors ${
                selectedCategory === cat
                  ? "bg-orange-600 text-white"
                  : "bg-slate-100 text-slate-600 hover:bg-slate-200"
              }`}
            >
              {cat}
            </button>
          ))}
        </div>

        {/* Search */}
        <div className="relative w-full md:w-64">
          <Search className="absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search dish or code..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full rounded-lg border border-slate-200 bg-slate-50 pl-9 pr-3 py-2 text-xs text-slate-800 focus:border-orange-500 focus:bg-white focus:outline-none"
          />
        </div>
      </div>

      {/* Menu Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {filteredItems.map((item) => (
          <div
            key={item.id}
            className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm hover:shadow-md transition-shadow flex flex-col justify-between"
          >
            <div>
              <div className="flex items-start justify-between">
                <div>
                  <div className="flex items-center space-x-2">
                    <span className="rounded bg-slate-100 px-1.5 py-0.5 text-[10px] font-bold text-slate-600">
                      {item.code}
                    </span>
                    <span className="text-xs text-slate-400 font-medium">{item.category}</span>
                  </div>
                  <h3 className="mt-1.5 text-base font-bold text-slate-900">{item.name}</h3>
                </div>
                <span className="text-base font-black text-slate-900">₹{item.price.toFixed(2)}</span>
              </div>

              <p className="mt-2 text-xs text-slate-500 line-clamp-2 leading-relaxed">{item.description}</p>

              {/* Tags */}
              <div className="mt-3 flex flex-wrap gap-1.5">
                {item.isVeg ? (
                  <span className="inline-flex items-center space-x-1 rounded bg-emerald-50 px-2 py-0.5 text-[10px] font-semibold text-emerald-700 border border-emerald-200">
                    <Leaf className="h-3 w-3" />
                    <span>VEG</span>
                  </span>
                ) : (
                  <span className="inline-flex items-center space-x-1 rounded bg-rose-50 px-2 py-0.5 text-[10px] font-semibold text-rose-700 border border-rose-200">
                    <span>NON-VEG</span>
                  </span>
                )}

                {item.isSpicy && (
                  <span className="inline-flex items-center space-x-1 rounded bg-amber-50 px-2 py-0.5 text-[10px] font-semibold text-amber-700 border border-amber-200">
                    <Flame className="h-3 w-3" />
                    <span>SPICY</span>
                  </span>
                )}

                {item.isGlutenFree && (
                  <span className="inline-flex items-center space-x-1 rounded bg-blue-50 px-2 py-0.5 text-[10px] font-semibold text-blue-700 border border-blue-200">
                    <span>GLUTEN-FREE</span>
                  </span>
                )}
              </div>
            </div>

            {/* Footer with Cost Margin Preview */}
            <div className="mt-4 pt-3 border-t border-slate-100 flex items-center justify-between text-xs">
              <div className="text-slate-500">
                Food Cost: <span className="font-bold text-emerald-600">{item.foodCostPct}%</span>
              </div>
              <div className="flex items-center space-x-2">
                <button className="rounded p-1 text-slate-400 hover:bg-slate-100 hover:text-slate-700">
                  <Edit3 className="h-4 w-4" />
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
