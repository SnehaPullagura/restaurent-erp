"use client";

import React, { useState } from "react";
import {
  Search,
  ShoppingCart,
  Plus,
  Minus,
  Trash2,
  Percent,
  CreditCard,
  QrCode,
  Banknote,
  Split,
  Printer,
  CheckCircle2,
  X,
  Sparkles,
  Users,
  Grid,
  ChefHat,
  ArrowRight,
} from "lucide-react";

interface PosDish {
  id: string;
  name: string;
  code: string;
  category: string;
  price: number;
  isVeg: boolean;
}

interface CartItem {
  id: string;
  menuItemId: string;
  name: string;
  price: number;
  quantity: number;
  instructions?: string;
}

const posDishes: PosDish[] = [
  { id: "1", name: "Murgh Makhani (Butter Chicken)", code: "MC-01", category: "Main Course", price: 420.0, isVeg: false },
  { id: "2", name: "Paneer Butter Masala", code: "MC-02", category: "Main Course", price: 360.0, isVeg: true },
  { id: "3", name: "Dum Gosht Biryani", code: "BR-01", category: "Biryani & Rice", price: 520.0, isVeg: false },
  { id: "4", name: "Chicken Tikka Biryani", code: "BR-02", category: "Biryani & Rice", price: 480.0, isVeg: false },
  { id: "5", name: "Tandoori Chicken Tikka", code: "ST-01", category: "Starters", price: 340.0, isVeg: false },
  { id: "6", name: "Paneer Tikka Shashlik", code: "ST-02", category: "Starters", price: 290.0, isVeg: true },
  { id: "7", name: "Garlic Butter Naan", code: "BR-03", category: "Breads", price: 85.0, isVeg: true },
  { id: "8", name: "Tandoori Roti (Butter)", code: "BR-04", category: "Breads", price: 45.0, isVeg: true },
  { id: "9", name: "Gulab Jamun with Rabri", code: "DS-01", category: "Desserts", price: 160.0, isVeg: true },
  { id: "10", name: "Masala Chai / Filter Coffee", code: "BV-01", category: "Beverages", price: 60.0, isVeg: true },
];

export default function PosPage() {
  const [serviceType, setServiceType] = useState<"DINE_IN" | "TAKEAWAY" | "DELIVERY" | "QUICK_SALE">("DINE_IN");
  const [selectedTable, setSelectedTable] = useState<string>("Table T-03");
  const [selectedCategory, setSelectedCategory] = useState<string>("ALL");
  const [searchQuery, setSearchQuery] = useState<string>("");
  const [cart, setCart] = useState<CartItem[]>([
    { id: "1", menuItemId: "1", name: "Murgh Makhani (Butter Chicken)", price: 420.0, quantity: 2 },
    { id: "2", menuItemId: "7", name: "Garlic Butter Naan", price: 85.0, quantity: 4 },
  ]);
  const [discountAmount, setDiscountAmount] = useState<number>(0.0);
  const [isPaymentOpen, setIsPaymentOpen] = useState<boolean>(false);
  const [paymentMethod, setPaymentMethod] = useState<"CASH" | "UPI" | "CARD" | "SPLIT">("UPI");
  const [isSuccessModal, setIsSuccessModal] = useState<boolean>(false);

  const categories = ["ALL", "Starters", "Main Course", "Biryani & Rice", "Breads", "Desserts", "Beverages"];

  // Cart math
  const subtotal = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
  const taxableAmount = Math.max(0, subtotal - discountAmount);
  const taxAmount = taxableAmount * 0.05; // 5% GST
  const grandTotal = taxableAmount + taxAmount;

  const addToCart = (dish: PosDish) => {
    setCart((prev) => {
      const existing = prev.find((item) => item.menuItemId === dish.id);
      if (existing) {
        return prev.map((item) =>
          item.menuItemId === dish.id ? { ...item, quantity: item.quantity + 1 } : item
        );
      }
      return [...prev, { id: String(Date.now()), menuItemId: dish.id, name: dish.name, price: dish.price, quantity: 1 }];
    });
  };

  const updateQuantity = (cartItemId: string, delta: number) => {
    setCart((prev) =>
      prev
        .map((item) => (item.id === cartItemId ? { ...item, quantity: Math.max(0, item.quantity + delta) } : item))
        .filter((item) => item.quantity > 0)
    );
  };

  const handleSettleOrder = () => {
    setIsPaymentOpen(false);
    setIsSuccessModal(true);
  };

  const handleNewOrder = () => {
    setCart([]);
    setDiscountAmount(0);
    setIsSuccessModal(false);
  };

  const filteredDishes = posDishes.filter((dish) => {
    if (selectedCategory !== "ALL" && dish.category !== selectedCategory) return false;
    if (searchQuery && !dish.name.toLowerCase().includes(searchQuery.toLowerCase()) && !dish.code.toLowerCase().includes(searchQuery.toLowerCase())) {
      return false;
    }
    return true;
  });

  return (
    <div className="flex h-[calc(100vh-6.5rem)] gap-4 overflow-hidden">
      {/* Left Area: Catalog & Quick Grid */}
      <div className="flex flex-1 flex-col overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm">
        {/* Top Control Bar: Service Type & Search */}
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 p-4">
          {/* Service Types */}
          <div className="flex rounded-xl bg-slate-100 p-1">
            {(["DINE_IN", "TAKEAWAY", "DELIVERY", "QUICK_SALE"] as const).map((type) => (
              <button
                key={type}
                onClick={() => setServiceType(type)}
                className={`rounded-lg px-3 py-1.5 text-xs font-bold transition-colors ${
                  serviceType === type ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
                }`}
              >
                {type.replace("_", " ")}
              </button>
            ))}
          </div>

          {/* Table Selector */}
          {serviceType === "DINE_IN" && (
            <div className="flex items-center space-x-2 rounded-lg bg-orange-50 px-3 py-1.5 border border-orange-200">
              <Grid className="h-4 w-4 text-orange-600" />
              <span className="text-xs font-bold text-orange-950">{selectedTable}</span>
            </div>
          )}

          {/* Search Box */}
          <div className="relative w-64">
            <Search className="absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
            <input
              type="text"
              placeholder="Search dish (code or name)..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full rounded-lg border border-slate-200 bg-slate-50 pl-9 pr-3 py-2 text-xs text-slate-800 focus:border-orange-500 focus:bg-white focus:outline-none"
            />
          </div>
        </div>

        {/* Category Filter Tabs */}
        <div className="flex overflow-x-auto border-b border-slate-100 px-4 py-2.5 gap-2 scrollbar-none">
          {categories.map((cat) => (
            <button
              key={cat}
              onClick={() => setSelectedCategory(cat)}
              className={`shrink-0 rounded-lg px-3 py-1.5 text-xs font-bold transition-colors ${
                selectedCategory === cat ? "bg-orange-600 text-white shadow-sm" : "bg-slate-50 text-slate-600 hover:bg-slate-100"
              }`}
            >
              {cat}
            </button>
          ))}
        </div>

        {/* Dish Items Grid */}
        <div className="flex-1 overflow-y-auto p-4 grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-3.5">
          {filteredDishes.map((dish) => (
            <button
              key={dish.id}
              onClick={() => addToCart(dish)}
              className="flex flex-col justify-between rounded-xl border border-slate-200 bg-white p-3.5 text-left shadow-xs hover:border-orange-500 hover:shadow-md transition-all active:scale-[0.98]"
            >
              <div>
                <div className="flex items-center justify-between">
                  <span className="text-[10px] font-bold text-slate-400">{dish.code}</span>
                  <span className={`h-2 w-2 rounded-full ${dish.isVeg ? "bg-emerald-500" : "bg-rose-500"}`} />
                </div>
                <h4 className="mt-1 text-xs font-bold text-slate-900 line-clamp-2">{dish.name}</h4>
              </div>
              <div className="mt-3 flex items-center justify-between pt-2 border-t border-slate-100">
                <span className="text-xs font-black text-slate-900">₹{dish.price.toFixed(2)}</span>
                <span className="flex h-6 w-6 items-center justify-center rounded-md bg-orange-50 text-orange-600 font-bold hover:bg-orange-600 hover:text-white transition-colors">
                  +
                </span>
              </div>
            </button>
          ))}
        </div>
      </div>

      {/* Right Area: Running Order Bill Cart */}
      <div className="flex w-96 flex-col overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm">
        {/* Cart Header */}
        <div className="flex items-center justify-between border-b border-slate-100 p-4">
          <div className="flex items-center space-x-2">
            <ShoppingCart className="h-5 w-5 text-orange-600" />
            <h3 className="text-sm font-bold text-slate-900">Active Order Cart</h3>
          </div>
          <span className="rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-bold text-slate-700">
            {cart.reduce((s, i) => s + i.quantity, 0)} items
          </span>
        </div>

        {/* Cart Items List */}
        <div className="flex-1 overflow-y-auto p-4 divide-y divide-slate-100">
          {cart.length === 0 ? (
            <div className="flex h-full flex-col items-center justify-center text-center text-slate-400">
              <ShoppingCart className="h-10 w-10 stroke-[1.5]" />
              <p className="mt-2 text-xs font-medium">Cart is empty</p>
              <p className="text-[11px] text-slate-400">Select dishes from the menu to build the order</p>
            </div>
          ) : (
            cart.map((item) => (
              <div key={item.id} className="py-3 flex items-center justify-between gap-2">
                <div className="flex-1 min-w-0">
                  <p className="text-xs font-bold text-slate-900 truncate">{item.name}</p>
                  <p className="text-[11px] text-slate-500 font-medium">₹{item.price.toFixed(2)} each</p>
                </div>

                {/* Quantity Controls */}
                <div className="flex items-center space-x-1.5 rounded-lg border border-slate-200 bg-slate-50 p-1">
                  <button
                    onClick={() => updateQuantity(item.id, -1)}
                    className="flex h-5 w-5 items-center justify-center rounded bg-white text-slate-600 shadow-xs hover:bg-slate-200"
                  >
                    <Minus className="h-3 w-3" />
                  </button>
                  <span className="w-5 text-center text-xs font-bold text-slate-900">{item.quantity}</span>
                  <button
                    onClick={() => updateQuantity(item.id, 1)}
                    className="flex h-5 w-5 items-center justify-center rounded bg-white text-slate-600 shadow-xs hover:bg-slate-200"
                  >
                    <Plus className="h-3 w-3" />
                  </button>
                </div>

                <div className="text-right w-16">
                  <span className="text-xs font-bold text-slate-900">
                    ₹{(item.price * item.quantity).toFixed(2)}
                  </span>
                </div>
              </div>
            ))
          )}
        </div>

        {/* Bill Summary & Settlement Actions */}
        <div className="border-t border-slate-100 bg-slate-50/50 p-4 space-y-3">
          <div className="space-y-1.5 text-xs text-slate-500">
            <div className="flex justify-between">
              <span>Subtotal:</span>
              <span className="font-semibold text-slate-800">₹{subtotal.toFixed(2)}</span>
            </div>
            {discountAmount > 0 && (
              <div className="flex justify-between text-emerald-600">
                <span>Discount Applied:</span>
                <span className="font-semibold">- ₹{discountAmount.toFixed(2)}</span>
              </div>
            )}
            <div className="flex justify-between">
              <span>Taxes (5% GST):</span>
              <span className="font-semibold text-slate-800">₹{taxAmount.toFixed(2)}</span>
            </div>
            <div className="pt-2 border-t border-slate-200 flex justify-between text-base font-black text-slate-900">
              <span>Total Payable:</span>
              <span className="text-orange-600">₹{grandTotal.toFixed(2)}</span>
            </div>
          </div>

          {/* Action Buttons */}
          <div className="grid grid-cols-2 gap-2 pt-2">
            <button
              onClick={() => setDiscountAmount(50.0)}
              className="flex items-center justify-center space-x-1 rounded-lg border border-slate-300 bg-white py-2 text-xs font-bold text-slate-700 hover:bg-slate-100"
            >
              <Percent className="h-3.5 w-3.5" />
              <span>Discount</span>
            </button>
            <button
              disabled={cart.length === 0}
              onClick={() => setIsPaymentOpen(true)}
              className="flex items-center justify-center space-x-1 rounded-lg bg-orange-600 py-2.5 text-xs font-bold text-white shadow-md hover:bg-orange-500 disabled:opacity-50 transition-colors"
            >
              <span>Settle Bill &rarr;</span>
            </button>
          </div>
        </div>
      </div>

      {/* Settle Bill Modal */}
      {isPaymentOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/60 backdrop-blur-xs p-4">
          <div className="w-full max-w-md rounded-2xl bg-white p-6 shadow-2xl space-y-6">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3">
              <h3 className="text-lg font-bold text-slate-900">Collect Payment</h3>
              <button onClick={() => setIsPaymentOpen(false)} className="text-slate-400 hover:text-slate-600">
                <X className="h-5 w-5" />
              </button>
            </div>

            <div className="text-center py-3 bg-orange-50 rounded-xl border border-orange-100">
              <span className="text-xs uppercase font-bold text-orange-600">Amount Due</span>
              <p className="text-3xl font-black text-slate-900 mt-0.5">₹{grandTotal.toFixed(2)}</p>
            </div>

            {/* Payment Method Selector */}
            <div className="grid grid-cols-2 gap-3">
              {[
                { method: "UPI", label: "UPI / QR", icon: QrCode },
                { method: "CASH", label: "Cash Drawer", icon: Banknote },
                { method: "CARD", label: "Credit/Debit Card", icon: CreditCard },
                { method: "SPLIT", label: "Split Payment", icon: Split },
              ].map((pm) => {
                const Icon = pm.icon;
                return (
                  <button
                    key={pm.method}
                    onClick={() => setPaymentMethod(pm.method as any)}
                    className={`flex items-center space-x-2.5 rounded-xl border p-3.5 text-xs font-bold transition-all ${
                      paymentMethod === pm.method
                        ? "border-orange-500 bg-orange-50/50 text-orange-950 ring-2 ring-orange-500/20"
                        : "border-slate-200 bg-white text-slate-700 hover:bg-slate-50"
                    }`}
                  >
                    <Icon className="h-4 w-4 text-orange-600 shrink-0" />
                    <span>{pm.label}</span>
                  </button>
                );
              })}
            </div>

            <button
              onClick={handleSettleOrder}
              className="flex w-full items-center justify-center space-x-2 rounded-xl bg-orange-600 py-3 text-sm font-bold text-white shadow-md hover:bg-orange-500 transition-colors"
            >
              <CheckCircle2 className="h-4 w-4" />
              <span>Confirm & Generate Tax Invoice</span>
            </button>
          </div>
        </div>
      )}

      {/* Bill Settled Success Receipt Modal */}
      {isSuccessModal && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/60 backdrop-blur-xs p-4">
          <div className="w-full max-w-sm rounded-2xl bg-white p-6 shadow-2xl text-center space-y-4">
            <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-emerald-100 text-emerald-600">
              <CheckCircle2 className="h-7 w-7" />
            </div>
            <h3 className="text-lg font-bold text-slate-900">Payment Settled Successfully!</h3>
            <p className="text-xs text-slate-500">
              Tax Invoice <strong>INV-202608-49210</strong> generated. Total: <strong>₹{grandTotal.toFixed(2)}</strong>
            </p>

            <div className="pt-3 border-t border-slate-100 flex gap-2">
              <button
                onClick={handleNewOrder}
                className="flex-1 rounded-xl bg-slate-900 py-2.5 text-xs font-bold text-white hover:bg-slate-800"
              >
                Next Order
              </button>
              <button
                onClick={() => window.print()}
                className="flex items-center justify-center space-x-1 rounded-xl border border-slate-200 bg-white px-4 py-2.5 text-xs font-bold text-slate-700 hover:bg-slate-100"
              >
                <Printer className="h-4 w-4" />
                <span>Print Bill</span>
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
