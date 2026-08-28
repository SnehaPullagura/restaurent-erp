"use client";

import React, { useState } from "react";
import {
  Boxes,
  Search,
  Plus,
  AlertTriangle,
  ArrowDownRight,
  ArrowUpRight,
  TrendingDown,
  History,
  Trash2,
  CheckCircle2,
  X,
  Scale,
} from "lucide-react";

interface StockItem {
  id: string;
  name: string;
  code: string;
  category: string;
  warehouse: string;
  currentQty: number;
  reorderLevel: number;
  unit: string;
  unitCost: number;
}

interface LedgerRow {
  id: string;
  timestamp: string;
  ingredient: string;
  warehouse: string;
  type: "PURCHASE_RECEIPT" | "RECIPE_CONSUMPTION" | "WASTAGE" | "PHYSICAL_ADJUSTMENT";
  qtyChange: number;
  balanceAfter: number;
  unit: string;
  ref: string;
}

const mockStock: StockItem[] = [
  { id: "1", name: "Boneless Chicken Breast", code: "ING-CHK", category: "Poultry & Meat", warehouse: "Cold Storage Walk-in", currentQty: 84.5, reorderLevel: 25.0, unit: "KG", unitCost: 280.0 },
  { id: "2", name: "Fresh Dairy Butter", code: "ING-BTR", category: "Dairy", warehouse: "Cold Storage Walk-in", currentQty: 18.0, reorderLevel: 20.0, unit: "KG", unitCost: 480.0 },
  { id: "3", name: "Aged Basmati Rice (XXL)", code: "ING-RCE", category: "Dry Pantry", warehouse: "Main Kitchen Pantry", currentQty: 240.0, reorderLevel: 50.0, unit: "KG", unitCost: 110.0 },
  { id: "4", name: "Fresh Paneer (Cottage Cheese)", code: "ING-PNR", category: "Dairy", warehouse: "Cold Storage Walk-in", currentQty: 6.2, reorderLevel: 10.0, unit: "KG", unitCost: 320.0 },
  { id: "5", name: "Tomato Puree (San Marzano)", code: "ING-TMT", category: "Dry Pantry", warehouse: "Main Kitchen Pantry", currentQty: 45.0, reorderLevel: 15.0, unit: "LITER", unitCost: 85.0 },
];

const mockLedger: LedgerRow[] = [
  { id: "1", timestamp: "12:42 PM", ingredient: "Boneless Chicken Breast", warehouse: "Cold Storage", type: "RECIPE_CONSUMPTION", qtyChange: -0.5, balanceAfter: 84.5, unit: "KG", ref: "ORD-20260828-491" },
  { id: "2", timestamp: "12:40 PM", ingredient: "Fresh Dairy Butter", warehouse: "Cold Storage", type: "RECIPE_CONSUMPTION", qtyChange: -0.12, balanceAfter: 18.0, unit: "KG", ref: "ORD-20260828-491" },
  { id: "3", timestamp: "11:15 AM", ingredient: "Fresh Paneer", warehouse: "Cold Storage", type: "WASTAGE", qtyChange: -1.5, balanceAfter: 6.2, unit: "KG", ref: "WST-202608-01" },
  { id: "4", timestamp: "09:30 AM", ingredient: "Aged Basmati Rice", warehouse: "Main Pantry", type: "PURCHASE_RECEIPT", qtyChange: 100.0, balanceAfter: 240.0, unit: "KG", ref: "GRN-202608-11" },
];

export default function InventoryPage() {
  const [activeTab, setActiveTab] = useState<"BALANCES" | "LEDGER">("BALANCES");
  const [stock, setStock] = useState<StockItem[]>(mockStock);
  const [ledger, setLedger] = useState<LedgerRow[]>(mockLedger);
  const [searchQuery, setSearchQuery] = useState("");
  const [isWastageModalOpen, setIsWastageModalOpen] = useState(false);

  // Wastage form state
  const [selectedIngredient, setSelectedIngredient] = useState(mockStock[0].id);
  const [wasteQty, setWasteQty] = useState(1.0);
  const [wasteReason, setWasteReason] = useState("SPOILAGE");

  const totalValuation = stock.reduce((sum, item) => sum + item.currentQty * item.unitCost, 0);
  const lowStockCount = stock.filter((item) => item.currentQty <= item.reorderLevel).length;

  const handleRecordWastage = (e: React.FormEvent) => {
    e.preventDefault();
    const item = stock.find((s) => s.id === selectedIngredient);
    if (!item) return;

    // Update stock and append ledger row
    setStock((prev) =>
      prev.map((s) => (s.id === selectedIngredient ? { ...s, currentQty: Math.max(0, s.currentQty - wasteQty) } : s))
    );

    setLedger((prev) => [
      {
        id: String(Date.now()),
        timestamp: "Just now",
        ingredient: item.name,
        warehouse: item.warehouse,
        type: "WASTAGE",
        qtyChange: -wasteQty,
        balanceAfter: Math.max(0, item.currentQty - wasteQty),
        unit: item.unit,
        ref: `WST-MANUAL-${wasteReason.slice(0, 4)}`,
      },
      ...prev,
    ]);

    setIsWastageModalOpen(false);
  };

  const filteredStock = stock.filter(
    (item) =>
      item.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
      item.code.toLowerCase().includes(searchQuery.toLowerCase())
  );

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Ledger-Driven Inventory & Wastage</h1>
          <p className="text-sm text-slate-500">Immutable stock ledger movements, real-time batch valuation, and automated recipe depletion.</p>
        </div>
        <div className="flex items-center space-x-3">
          <button
            onClick={() => setIsWastageModalOpen(true)}
            className="inline-flex items-center space-x-2 rounded-lg border border-rose-200 bg-rose-50 px-4 py-2 text-sm font-semibold text-rose-700 hover:bg-rose-100 transition-colors"
          >
            <Trash2 className="h-4 w-4" />
            <span>Record Wastage</span>
          </button>
        </div>
      </div>

      {/* Overview Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Total Stock Valuation</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">₹{totalValuation.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</p>
          <span className="text-xs font-medium text-slate-500">Across 3 Warehouses (FIFO)</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Low Stock Reorder Alerts</span>
          <p className="mt-2 text-2xl font-bold text-amber-600">{lowStockCount} Items</p>
          <span className="text-xs font-medium text-slate-500">Below minimum safety threshold</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Today's Wastage Cost</span>
          <p className="mt-2 text-2xl font-bold text-rose-600">₹480.00</p>
          <span className="text-xs font-medium text-slate-500">0.57% of daily gross sales</span>
        </div>
      </div>

      {/* Tabs & Search */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4 rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
        <div className="flex rounded-xl bg-slate-100 p-1">
          <button
            onClick={() => setActiveTab("BALANCES")}
            className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
              activeTab === "BALANCES" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
            }`}
          >
            Live Stock Balances
          </button>
          <button
            onClick={() => setActiveTab("LEDGER")}
            className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
              activeTab === "LEDGER" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
            }`}
          >
            Stock Movement Ledger
          </button>
        </div>

        <div className="relative w-full sm:w-64">
          <Search className="absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search ingredient or code..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full rounded-lg border border-slate-200 bg-slate-50 pl-9 pr-3 py-2 text-xs text-slate-800 focus:border-orange-500 focus:bg-white focus:outline-none"
          />
        </div>
      </div>

      {/* Tab 1: Live Stock Balances Table */}
      {activeTab === "BALANCES" && (
        <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
              <tr>
                <th className="px-6 py-3.5">Ingredient Name</th>
                <th className="px-6 py-3.5">Warehouse Location</th>
                <th className="px-6 py-3.5">Current Stock</th>
                <th className="px-6 py-3.5">Unit Cost</th>
                <th className="px-6 py-3.5">Total Valuation</th>
                <th className="px-6 py-3.5">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {filteredStock.map((item) => {
                const isLow = item.currentQty <= item.reorderLevel;
                const rowVal = item.currentQty * item.unitCost;
                return (
                  <tr key={item.id} className="hover:bg-slate-50/60 transition-colors">
                    <td className="px-6 py-4 font-semibold text-slate-900">
                      <div>{item.name}</div>
                      <span className="text-[10px] font-mono text-slate-400">{item.code}</span>
                    </td>
                    <td className="px-6 py-4 text-slate-600">{item.warehouse}</td>
                    <td className="px-6 py-4 font-bold text-slate-900">
                      {item.currentQty} {item.unit}
                    </td>
                    <td className="px-6 py-4 text-slate-600">₹{item.unitCost.toFixed(2)} / {item.unit}</td>
                    <td className="px-6 py-4 font-black text-slate-900">₹{rowVal.toFixed(2)}</td>
                    <td className="px-6 py-4">
                      {isLow ? (
                        <span className="inline-flex items-center space-x-1 rounded-full bg-amber-100 px-2.5 py-0.5 text-[11px] font-bold text-amber-800">
                          <AlertTriangle className="h-3 w-3" />
                          <span>LOW STOCK</span>
                        </span>
                      ) : (
                        <span className="inline-flex items-center rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-800">
                          HEALTHY
                        </span>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}

      {/* Tab 2: Immutable Stock Ledger Table */}
      {activeTab === "LEDGER" && (
        <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
              <tr>
                <th className="px-6 py-3.5">Time</th>
                <th className="px-6 py-3.5">Ingredient</th>
                <th className="px-6 py-3.5">Movement Type</th>
                <th className="px-6 py-3.5">Change Qty</th>
                <th className="px-6 py-3.5">Balance After</th>
                <th className="px-6 py-3.5">Reference Document</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {ledger.map((row) => (
                <tr key={row.id} className="hover:bg-slate-50/60 transition-colors">
                  <td className="px-6 py-4 text-slate-500 font-medium">{row.timestamp}</td>
                  <td className="px-6 py-4 font-semibold text-slate-900">{row.ingredient}</td>
                  <td className="px-6 py-4">
                    <span className="rounded bg-slate-100 px-2 py-0.5 text-[10px] font-bold text-slate-700">
                      {row.type}
                    </span>
                  </td>
                  <td className="px-6 py-4 font-bold">
                    <span className={row.qtyChange < 0 ? "text-rose-600" : "text-emerald-600"}>
                      {row.qtyChange > 0 ? `+${row.qtyChange}` : row.qtyChange} {row.unit}
                    </span>
                  </td>
                  <td className="px-6 py-4 font-black text-slate-900">
                    {row.balanceAfter} {row.unit}
                  </td>
                  <td className="px-6 py-4 font-mono text-slate-600">{row.ref}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* Record Wastage Modal */}
      {isWastageModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/60 backdrop-blur-xs p-4">
          <form onSubmit={handleRecordWastage} className="w-full max-w-md rounded-2xl bg-white p-6 shadow-2xl space-y-4">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3">
              <h3 className="text-base font-bold text-slate-900">Record Wastage / Spoilage</h3>
              <button type="button" onClick={() => setIsWastageModalOpen(false)} className="text-slate-400 hover:text-slate-600">
                <X className="h-5 w-5" />
              </button>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Select Raw Ingredient</label>
              <select
                value={selectedIngredient}
                onChange={(e) => setSelectedIngredient(e.target.value)}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              >
                {stock.map((s) => (
                  <option key={s.id} value={s.id}>
                    {s.name} (Current: {s.currentQty} {s.unit})
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Wastage Quantity</label>
              <input
                type="number"
                step="0.1"
                min="0.1"
                value={wasteQty}
                onChange={(e) => setWasteQty(Number(e.target.value))}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Reason Category</label>
              <select
                value={wasteReason}
                onChange={(e) => setWasteReason(e.target.value)}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              >
                <option value="SPOILAGE">SPOILAGE / ROT</option>
                <option value="EXPIRY">EXPIRY DATE PASSED</option>
                <option value="PREPARATION_WASTE">OVER-PREPARATION / TRIM WASTE</option>
                <option value="COOKING_ERROR">BURNT / COOKING ERROR</option>
                <option value="DAMAGED">DAMAGED IN STORAGE</option>
                <option value="CUSTOMER_RETURN">CUSTOMER RETURN</option>
              </select>
            </div>

            <button
              type="submit"
              className="mt-4 w-full rounded-xl bg-rose-600 py-2.5 text-xs font-bold text-white shadow-md hover:bg-rose-500"
            >
              Confirm & Post Wastage Entry
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
