"use client";

import React, { useState } from "react";
import {
  Bot,
  Sparkles,
  Send,
  AlertTriangle,
  TrendingUp,
  Scale,
  ChefHat,
  Lightbulb,
  CheckCircle2,
  ArrowRight,
} from "lucide-react";

interface ProfitDish {
  name: string;
  category: string;
  price: number;
  bomCost: number;
  laborCost: number;
  pkgFee: number;
  netMargin: number;
  marginPct: number;
  recommendation: string;
}

interface VarianceItem {
  ingredient: string;
  unit: string;
  theoretical: number;
  actual: number;
  varianceQty: number;
  costLoss: number;
  cause: string;
}

const mockProfitDishes: ProfitDish[] = [
  { name: "Garlic Butter Naan", category: "Breads", price: 85.0, bomCost: 12.5, laborCost: 15.3, pkgFee: 4.2, netMargin: 53.0, marginPct: 62.4, recommendation: "Star Profit Driver: Feature on POS header upsell." },
  { name: "Murgh Makhani (Butter Chicken)", category: "Main Course", price: 420.0, bomCost: 112.0, laborCost: 75.6, pkgFee: 18.3, netMargin: 214.1, marginPct: 51.0, recommendation: "Optimal Margin: Bundle with Naan + Mocktail for maximum check size." },
  { name: "Dum Gosht Biryani", category: "Biryani & Rice", price: 520.0, bomCost: 155.0, laborCost: 93.6, pkgFee: 22.8, netMargin: 248.6, marginPct: 47.8, recommendation: "High Value: Pre-portion spices to maintain consistent yield." },
  { name: "Paneer Butter Masala", category: "Main Course", price: 360.0, bomCost: 87.0, laborCost: 64.8, pkgFee: 17.4, netMargin: 190.8, marginPct: 53.0, recommendation: "High Vegetarian Margin: Promote in dinner rush." },
];

const mockVariances: VarianceItem[] = [
  { ingredient: "Boneless Chicken Breast", unit: "KG", theoretical: 24.5, actual: 27.8, varianceQty: 3.3, costLoss: 924.0, cause: "Over-portioning on Dinner Grill Station (94% confidence)" },
  { ingredient: "Fresh Dairy Butter", unit: "KG", theoretical: 12.0, actual: 13.1, varianceQty: 1.1, costLoss: 528.0, cause: "Prep trim & melting waste during batch cooking" },
  { ingredient: "Fresh Paneer", unit: "KG", theoretical: 18.0, actual: 18.4, varianceQty: 0.4, costLoss: 128.0, cause: "Minor portioning variance (within normal tolerance)" },
];

export default function AiPage() {
  const [activeTab, setActiveTab] = useState<"PROFIT" | "VARIANCE" | "ASSISTANT">("PROFIT");
  const [chatMessages, setChatMessages] = useState<Array<{ role: "user" | "assistant"; text: string; metrics?: any }>>([
    {
      role: "assistant",
      text: "Hello! I am your **RestaurantOS AI Operations Assistant**. I continuously analyze your sales, recipe BOMs, kitchen SLAs, inventory depletion, and financial ledgers to maximize profitability and eliminate waste. How can I assist you today?",
    },
  ]);
  const [inputQuery, setInputQuery] = useState("");
  const [isTyping, setIsTyping] = useState(false);

  const handleSendQuery = (customText?: string) => {
    const q = customText || inputQuery;
    if (!q.trim()) return;

    setChatMessages((prev) => [...prev, { role: "user", text: q }]);
    setInputQuery("");
    setIsTyping(true);

    setTimeout(() => {
      let reply = "";
      let metrics = undefined;
      const lower = q.toLowerCase();

      if (lower.includes("profit") || lower.includes("margin") || lower.includes("dish")) {
        reply = "Your highest margin item today is **Garlic Butter Naan (62.4% net contribution margin)**, while **Murgh Makhani** generated the highest absolute profit (₹214.10 per portion).";
        metrics = {
          "Highest Net Margin %": "Garlic Butter Naan (62.4%)",
          "Highest Absolute Cash Profit": "Dum Gosht Biryani (₹248.60/dish)",
          "Recommended POS Action": "Trigger automated Biryani + Naan combo prompt",
        };
      } else if (lower.includes("waste") || lower.includes("chicken") || lower.includes("variance")) {
        reply = "Anomalous consumption detected: **Boneless Chicken Breast** actual consumption was **3.3 KG higher than theoretical BOM (13.4% variance)**, causing a ₹924.00 loss due to over-portioning on the dinner grill station.";
        metrics = {
          "Variance Root Cause": "Over-portioning on Grill Station",
          "Loss Impact": "₹924.00",
          "Suggested Action": "Sous Chef portion calibration check before 19:00",
        };
      } else {
        reply = "Today's restaurant operations are running at **92.4% overall efficiency**. Food cost is controlled at **27.2%**, kitchen prep SLA is **11.4 mins**, and projected daily gross sales will reach **₹88,400.00**.";
        metrics = {
          "Projected Revenue": "₹88,400.00",
          "Food Cost %": "27.2% (Target < 28.0%)",
          "Table Turn Time": "44 mins average",
        };
      }

      setChatMessages((prev) => [...prev, { role: "assistant", text: reply, metrics }]);
      setIsTyping(false);
    }, 700);
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <div className="flex items-center space-x-2">
            <span className="rounded-md bg-orange-500/20 px-2 py-0.5 text-xs font-bold uppercase tracking-wider text-orange-600 border border-orange-500/30">
              Intelligence Engine
            </span>
          </div>
          <h1 className="mt-1.5 text-2xl font-bold text-slate-900 tracking-tight">AI Restaurant Operations & Profit Engine</h1>
          <p className="text-sm text-slate-500">Contribution margin optimization, theoretical vs actual food cost variance, and conversational assistant.</p>
        </div>
      </div>

      {/* Tabs */}
      <div className="flex rounded-xl bg-slate-100 p-1 w-fit">
        <button
          onClick={() => setActiveTab("PROFIT")}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeTab === "PROFIT" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
          }`}
        >
          Contribution Margin Engine
        </button>
        <button
          onClick={() => setActiveTab("VARIANCE")}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeTab === "VARIANCE" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
          }`}
        >
          Food Cost Variance Intelligence
        </button>
        <button
          onClick={() => setActiveTab("ASSISTANT")}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeTab === "ASSISTANT" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
          }`}
        >
          AI Operations Assistant (Chat)
        </button>
      </div>

      {/* Tab 1: Contribution Margin Matrix */}
      {activeTab === "PROFIT" && (
        <div className="space-y-5">
          <div className="rounded-2xl bg-gradient-to-r from-slate-900 to-slate-800 p-6 text-white shadow-lg flex flex-col md:flex-row items-center justify-between gap-4">
            <div>
              <div className="flex items-center space-x-2">
                <Sparkles className="h-5 w-5 text-orange-400" />
                <h3 className="text-base font-bold">Comprehensive Menu Contribution Equation</h3>
              </div>
              <p className="mt-1 text-xs text-slate-300">
                $$\text{Margin} = \text{Selling Price} - \text{BOM Cost} - \text{Packaging} - \text{Payment Fee (1.5\%)} - \text{Labor (18\%)} - \text{OpEx (5\%)}$$
              </p>
            </div>
            <div className="rounded-xl bg-slate-800/80 px-4 py-3 border border-slate-700 text-center">
              <span className="text-[10px] uppercase font-bold text-slate-400">Average Net Margin</span>
              <p className="text-xl font-black text-emerald-400">53.5%</p>
            </div>
          </div>

          <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
            <table className="w-full text-left text-xs">
              <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
                <tr>
                  <th className="px-6 py-3.5">Menu Dish Item</th>
                  <th className="px-6 py-3.5">Selling Price</th>
                  <th className="px-6 py-3.5">BOM Cost</th>
                  <th className="px-6 py-3.5">Allocated Labor</th>
                  <th className="px-6 py-3.5">Net Contribution</th>
                  <th className="px-6 py-3.5">Margin %</th>
                  <th className="px-6 py-3.5">AI Recommendation</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {mockProfitDishes.map((dish) => (
                  <tr key={dish.name} className="hover:bg-slate-50/60 transition-colors">
                    <td className="px-6 py-4 font-bold text-slate-900">
                      <div>{dish.name}</div>
                      <span className="text-[10px] font-normal text-slate-400">{dish.category}</span>
                    </td>
                    <td className="px-6 py-4 font-black text-slate-900">₹{dish.price.toFixed(2)}</td>
                    <td className="px-6 py-4 text-rose-600 font-semibold">₹{dish.bomCost.toFixed(2)}</td>
                    <td className="px-6 py-4 text-slate-600">₹{dish.laborCost.toFixed(2)}</td>
                    <td className="px-6 py-4 font-black text-emerald-600">₹{dish.netMargin.toFixed(2)}</td>
                    <td className="px-6 py-4 font-black text-emerald-700">{dish.marginPct}%</td>
                    <td className="px-6 py-4 text-[11px] text-slate-600 leading-relaxed font-medium">{dish.recommendation}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Tab 2: Food Cost Variance Intelligence */}
      {activeTab === "VARIANCE" && (
        <div className="space-y-5">
          <div className="rounded-xl border border-amber-200 bg-amber-50/60 p-5 flex items-start space-x-3">
            <AlertTriangle className="h-5 w-5 text-amber-600 shrink-0 mt-0.5" />
            <div>
              <h4 className="text-xs font-bold text-amber-900 uppercase tracking-wider">Automated Discrepancy Detection</h4>
              <p className="mt-1 text-xs text-amber-800 leading-relaxed">
                The Food Cost Intelligence engine compares <strong>Theoretical Recipe Consumption</strong> (Sales volume $\times$ BOM) against <strong>Actual Stock Reduction</strong> in the ledger to flag portion drift, unauthorized waste, and shrinkage.
              </p>
            </div>
          </div>

          <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
            <table className="w-full text-left text-xs">
              <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
                <tr>
                  <th className="px-6 py-3.5">Raw Ingredient</th>
                  <th className="px-6 py-3.5">Theoretical Consumption</th>
                  <th className="px-6 py-3.5">Actual Physical Consumption</th>
                  <th className="px-6 py-3.5">Variance (Loss)</th>
                  <th className="px-6 py-3.5">Financial Impact (₹)</th>
                  <th className="px-6 py-3.5">Root Cause Classification</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {mockVariances.map((v) => (
                  <tr key={v.ingredient} className="hover:bg-slate-50/60 transition-colors">
                    <td className="px-6 py-4 font-bold text-slate-900">{v.ingredient}</td>
                    <td className="px-6 py-4 text-slate-700 font-semibold">{v.theoretical} {v.unit}</td>
                    <td className="px-6 py-4 text-slate-900 font-bold">{v.actual} {v.unit}</td>
                    <td className="px-6 py-4 font-black text-rose-600">+{v.varianceQty} {v.unit}</td>
                    <td className="px-6 py-4 font-black text-rose-700">₹{v.costLoss.toFixed(2)}</td>
                    <td className="px-6 py-4 text-[11px] font-semibold text-slate-800">{v.cause}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Tab 3: Interactive AI Assistant Chat Drawer */}
      {activeTab === "ASSISTANT" && (
        <div className="rounded-2xl border border-slate-200 bg-white shadow-sm flex flex-col h-[550px]">
          {/* Chat Header */}
          <div className="p-4 border-b border-slate-100 flex items-center space-x-3 bg-slate-50 rounded-t-2xl">
            <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-orange-600 text-white font-bold">
              <Bot className="h-5 w-5" />
            </div>
            <div>
              <h3 className="text-xs font-bold text-slate-900">RestaurantOS Operational Intelligence Assistant</h3>
              <p className="text-[10px] text-slate-500">Grounded on real-time sales, POS receipts, inventory balances, and P&L data.</p>
            </div>
          </div>

          {/* Chat Messages Log */}
          <div className="flex-1 overflow-y-auto p-4 space-y-4">
            {chatMessages.map((msg, idx) => (
              <div
                key={idx}
                className={`flex flex-col ${msg.role === "user" ? "items-end" : "items-start"}`}
              >
                <div
                  className={`max-w-xl rounded-2xl p-4 text-xs leading-relaxed ${
                    msg.role === "user"
                      ? "bg-orange-600 text-white rounded-br-none"
                      : "bg-slate-100 text-slate-800 rounded-bl-none border border-slate-200"
                  }`}
                >
                  <p>{msg.text}</p>

                  {msg.metrics && (
                    <div className="mt-3 rounded-xl bg-white p-3 border border-slate-200 text-slate-800 space-y-1.5 shadow-xs">
                      {Object.entries(msg.metrics).map(([k, v]) => (
                        <div key={k} className="flex justify-between text-[11px]">
                          <span className="font-semibold text-slate-500">{k}:</span>
                          <span className="font-bold text-slate-900">{String(v)}</span>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            ))}

            {isTyping && (
              <div className="flex items-center space-x-2 text-xs text-slate-400">
                <Bot className="h-4 w-4 text-orange-600 animate-pulse" />
                <span>AI Assistant is analyzing restaurant data...</span>
              </div>
            )}
          </div>

          {/* Quick Question Prompts */}
          <div className="p-3 border-t border-slate-100 bg-slate-50 flex flex-wrap gap-2">
            {[
              "What were our most profitable dishes today?",
              "Why was boneless chicken food cost higher this week?",
              "What is our projected dinner revenue tonight?",
            ].map((q) => (
              <button
                key={q}
                onClick={() => handleSendQuery(q)}
                className="rounded-lg bg-white border border-slate-200 px-3 py-1 text-[11px] font-semibold text-slate-700 hover:border-orange-500 hover:text-orange-600 transition-colors"
              >
                {q}
              </button>
            ))}
          </div>

          {/* Chat Input Bar */}
          <div className="p-4 border-t border-slate-100 flex items-center space-x-2">
            <input
              type="text"
              placeholder="Ask anything about profitability, food cost, staff productivity..."
              value={inputQuery}
              onChange={(e) => setInputQuery(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && handleSendQuery()}
              className="flex-1 rounded-xl border border-slate-200 bg-slate-50 px-4 py-2.5 text-xs text-slate-900 focus:border-orange-500 focus:bg-white focus:outline-none"
            />
            <button
              onClick={() => handleSendQuery()}
              className="flex h-10 w-10 items-center justify-center rounded-xl bg-orange-600 text-white hover:bg-orange-500 transition-colors shadow-sm"
            >
              <Send className="h-4 w-4" />
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
