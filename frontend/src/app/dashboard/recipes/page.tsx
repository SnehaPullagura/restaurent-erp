"use client";

import React, { useState } from "react";
import { Plus, Calculator, ChefHat, Sparkles, Scale, Trash2, ArrowRight, Check } from "lucide-react";

interface RecipeIngredientRow {
  id: string;
  name: string;
  quantity: number;
  unit: string;
  unitCost: number;
  wastePct: number;
}

export default function RecipesPage() {
  const [recipeName, setRecipeName] = useState("Murgh Makhani (Butter Chicken) - Standard Portion");
  const [sellingPrice, setSellingPrice] = useState<number>(420.0);
  const [wasteFactor, setWasteFactor] = useState<number>(5.0); // 5% recipe prep waste
  const [packagingCost, setPackagingCost] = useState<number>(12.0);
  const [paymentFeePct, setPaymentFeePct] = useState<number>(1.5); // 1.5% UPI/Card fee

  const [ingredients, setIngredients] = useState<RecipeIngredientRow[]>([
    { id: "1", name: "Boneless Chicken Breast", quantity: 250, unit: "GRAM", unitCost: 0.28, wastePct: 2.0 },
    { id: "2", name: "Fresh Cream & Butter", quantity: 60, unit: "GRAM", unitCost: 0.45, wastePct: 0.0 },
    { id: "3", name: "Tomato Puree & Gravy Base", quantity: 150, unit: "GRAM", unitCost: 0.08, wastePct: 3.0 },
    { id: "4", name: "Aromatic Spice Blend & Cashews", quantity: 30, unit: "GRAM", unitCost: 0.55, wastePct: 1.0 },
  ]);

  // Calculations
  const rawIngredientCost = ingredients.reduce((sum, item) => {
    const effectiveQty = item.quantity * (1 + item.wastePct / 100);
    return sum + effectiveQty * item.unitCost;
  }, 0);

  const totalBOMCost = rawIngredientCost * (1 + wasteFactor / 100);
  const paymentFeeCost = (sellingPrice * paymentFeePct) / 100;
  const directCOGS = totalBOMCost + packagingCost + paymentFeeCost;
  const contributionMargin = sellingPrice - directCOGS;
  const foodCostPct = (totalBOMCost / sellingPrice) * 100;
  const contributionMarginPct = (contributionMargin / sellingPrice) * 100;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Recipe & Bill of Materials (BOM)</h1>
          <p className="text-sm text-slate-500">Live ingredient costing, prep waste factor, and contribution margin engine.</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left Column: BOM Ingredient Builder */}
        <div className="lg:col-span-2 space-y-5 rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <div>
            <label className="text-xs font-bold uppercase tracking-wider text-slate-500">Recipe Target Dish</label>
            <input
              type="text"
              value={recipeName}
              onChange={(e) => setRecipeName(e.target.value)}
              className="mt-1.5 w-full rounded-lg border border-slate-300 px-3.5 py-2 text-sm font-semibold text-slate-900 focus:border-orange-500 focus:outline-none"
            />
          </div>

          {/* Ingredients Table */}
          <div>
            <div className="flex items-center justify-between pb-2 border-b border-slate-100">
              <span className="text-xs font-bold uppercase tracking-wider text-slate-500">Raw Ingredients & Quantities</span>
              <button
                onClick={() =>
                  setIngredients([
                    ...ingredients,
                    {
                      id: String(Date.now()),
                      name: "Garlic & Ginger Paste",
                      quantity: 20,
                      unit: "GRAM",
                      unitCost: 0.15,
                      wastePct: 0.0,
                    },
                  ])
                }
                className="inline-flex items-center space-x-1 text-xs font-bold text-orange-600 hover:text-orange-700"
              >
                <Plus className="h-3.5 w-3.5" />
                <span>Add Ingredient</span>
              </button>
            </div>

            <div className="mt-3 divide-y divide-slate-100">
              {ingredients.map((item, idx) => {
                const rowCost = item.quantity * (1 + item.wastePct / 100) * item.unitCost;
                return (
                  <div key={item.id} className="py-3 flex items-center justify-between gap-3 text-xs">
                    <div className="flex-1 font-semibold text-slate-800">{item.name}</div>
                    <div className="w-20 font-medium text-slate-600">
                      {item.quantity} {item.unit}
                    </div>
                    <div className="w-20 text-slate-500">@ ₹{item.unitCost}/unit</div>
                    <div className="w-20 font-bold text-slate-900">₹{rowCost.toFixed(2)}</div>
                    <button
                      onClick={() => setIngredients(ingredients.filter((_, i) => i !== idx))}
                      className="text-slate-400 hover:text-rose-600 p-1"
                    >
                      <Trash2 className="h-3.5 w-3.5" />
                    </button>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Operational Variables */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 pt-4 border-t border-slate-100 text-xs">
            <div>
              <label className="font-semibold text-slate-600">Recipe Prep Waste %</label>
              <input
                type="number"
                value={wasteFactor}
                onChange={(e) => setWasteFactor(Number(e.target.value))}
                className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-1.5 font-semibold text-slate-900"
              />
            </div>
            <div>
              <label className="font-semibold text-slate-600">Packaging Cost (₹)</label>
              <input
                type="number"
                value={packagingCost}
                onChange={(e) => setPackagingCost(Number(e.target.value))}
                className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-1.5 font-semibold text-slate-900"
              />
            </div>
            <div>
              <label className="font-semibold text-slate-600">Selling Price (₹)</label>
              <input
                type="number"
                value={sellingPrice}
                onChange={(e) => setSellingPrice(Number(e.target.value))}
                className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-1.5 font-semibold text-slate-900"
              />
            </div>
          </div>
        </div>

        {/* Right Column: Live Profit Engine Card */}
        <div className="rounded-2xl border border-slate-200 bg-gradient-to-b from-slate-900 to-slate-950 p-6 text-white shadow-xl flex flex-col justify-between">
          <div>
            <div className="flex items-center space-x-2">
              <Sparkles className="h-5 w-5 text-orange-400" />
              <h3 className="text-base font-bold tracking-tight text-white">Live Profit Engine</h3>
            </div>
            <p className="mt-1 text-xs text-slate-400">Instant margin computation for menu engineering.</p>

            <div className="mt-6 space-y-3.5 text-xs">
              <div className="flex justify-between text-slate-300">
                <span>Menu Selling Price:</span>
                <span className="font-bold text-white">₹{sellingPrice.toFixed(2)}</span>
              </div>
              <div className="flex justify-between text-slate-400">
                <span>Raw Ingredient BOM Cost:</span>
                <span className="text-rose-400 font-semibold">- ₹{totalBOMCost.toFixed(2)}</span>
              </div>
              <div className="flex justify-between text-slate-400">
                <span>Packaging Allowance:</span>
                <span className="text-rose-400 font-semibold">- ₹{packagingCost.toFixed(2)}</span>
              </div>
              <div className="flex justify-between text-slate-400">
                <span>Merchant Payment Fee ({paymentFeePct}%):</span>
                <span className="text-rose-400 font-semibold">- ₹{paymentFeeCost.toFixed(2)}</span>
              </div>

              <div className="pt-3 border-t border-slate-800 flex justify-between text-sm font-bold text-emerald-400">
                <span>Contribution Margin:</span>
                <span>₹{contributionMargin.toFixed(2)}</span>
              </div>
            </div>

            {/* Visual Margin Gauges */}
            <div className="mt-6 grid grid-cols-2 gap-3">
              <div className="rounded-xl bg-slate-800/80 p-3 border border-slate-700">
                <span className="text-[10px] uppercase font-bold text-slate-400">Food Cost %</span>
                <p className="mt-1 text-xl font-black text-white">{foodCostPct.toFixed(1)}%</p>
                <span className="text-[10px] text-emerald-400 font-semibold">Optimal (&lt; 30%)</span>
              </div>
              <div className="rounded-xl bg-slate-800/80 p-3 border border-slate-700">
                <span className="text-[10px] uppercase font-bold text-slate-400">Margin %</span>
                <p className="mt-1 text-xl font-black text-emerald-400">{contributionMarginPct.toFixed(1)}%</p>
                <span className="text-[10px] text-slate-400 font-semibold">High Profit Star</span>
              </div>
            </div>
          </div>

          <button className="mt-6 flex w-full items-center justify-center space-x-2 rounded-xl bg-orange-600 py-3 text-xs font-bold text-white shadow-md hover:bg-orange-500 transition-colors">
            <Check className="h-4 w-4" />
            <span>Save & Publish Recipe BOM</span>
          </button>
        </div>
      </div>
    </div>
  );
}
