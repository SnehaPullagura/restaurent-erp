"use client";

import React, { useState } from "react";
import {
  BarChart3,
  TrendingUp,
  PieChart,
  Calendar,
  Download,
  Flame,
  Sparkles,
  ArrowUpRight,
  ShieldCheck,
} from "lucide-react";

interface PmixDish {
  id: string;
  name: string;
  category: string;
  units: number;
  revenue: number;
  marginPct: number;
  classification: "STAR" | "PLOWHORSE" | "PUZZLE" | "DOG";
}

const mockPmixDishes: PmixDish[] = [
  { id: "1", name: "Murgh Makhani (Butter Chicken)", category: "Main Course", units: 48, revenue: 20160.0, marginPct: 73.5, classification: "STAR" },
  { id: "2", name: "Dum Gosht Biryani", category: "Biryani & Rice", units: 36, revenue: 18720.0, marginPct: 70.2, classification: "STAR" },
  { id: "3", name: "Garlic Butter Naan", category: "Breads", units: 120, revenue: 10200.0, marginPct: 85.2, classification: "STAR" },
  { id: "4", name: "Paneer Butter Masala", category: "Main Course", units: 28, revenue: 10080.0, marginPct: 75.8, classification: "STAR" },
  { id: "5", name: "Special Mutton Rara", category: "Main Course", units: 8, revenue: 4640.0, marginPct: 68.0, classification: "PUZZLE" },
  { id: "6", name: "Plain Steamed Rice", category: "Breads", units: 45, revenue: 4500.0, marginPct: 42.0, classification: "PLOWHORSE" },
];

const mockHourly = [
  { hour: "12:00 PM", sales: 6400, orders: 12, laborPct: 19.2 },
  { hour: "01:00 PM", sales: 14200, orders: 24, laborPct: 14.5 },
  { hour: "02:00 PM", sales: 11800, orders: 20, laborPct: 16.0 },
  { hour: "07:00 PM", sales: 12500, orders: 22, laborPct: 15.2 },
  { hour: "08:00 PM", sales: 22400, orders: 38, laborPct: 11.8 },
  { hour: "09:00 PM", sales: 18200, orders: 31, laborPct: 13.4 },
];

export default function ReportsPage() {
  const [dishes, setDishes] = useState<PmixDish[]>(mockPmixDishes);

  const badgeStyles = {
    STAR: "bg-emerald-100 text-emerald-800 border-emerald-200",
    PLOWHORSE: "bg-blue-100 text-blue-800 border-blue-200",
    PUZZLE: "bg-purple-100 text-purple-800 border-purple-200",
    DOG: "bg-rose-100 text-rose-800 border-rose-200",
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Business Intelligence & Analytics Suite</h1>
          <p className="text-sm text-slate-500">Product Mix (PMIX) menu engineering, sales velocity, and tax reconciliation.</p>
        </div>
        <button
          onClick={() => window.print()}
          className="inline-flex items-center space-x-2 rounded-lg border border-slate-200 bg-white px-4 py-2 text-sm font-semibold text-slate-700 shadow-xs hover:bg-slate-50 transition-colors"
        >
          <Download className="h-4 w-4" />
          <span>Export Full Analytics PDF</span>
        </button>
      </div>

      {/* Overview Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Total Day Revenue</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">₹85,500.00</p>
          <span className="text-xs font-medium text-slate-500">Peak hour: 08:00 PM - 09:00 PM (₹22,400)</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Average Check Size (AOV)</span>
          <p className="mt-2 text-2xl font-bold text-emerald-600">₹624.00</p>
          <span className="text-xs font-medium text-slate-500">+8.5% over weekly baseline</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">5% GST Collected</span>
          <p className="mt-2 text-2xl font-bold text-indigo-600">₹4,071.42</p>
          <span className="text-xs font-medium text-slate-500">₹2,035.71 CGST + ₹2,035.71 SGST</span>
        </div>
      </div>

      {/* Product Mix (PMIX) Table */}
      <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm space-y-4 p-5">
        <div className="flex items-center justify-between border-b border-slate-100 pb-3">
          <div>
            <h3 className="text-sm font-bold text-slate-900">Product Mix (PMIX) Menu Engineering Matrix</h3>
            <p className="text-xs text-slate-500">Volume vs Profitability classification for dynamic pricing.</p>
          </div>
          <span className="rounded-full bg-emerald-50 px-3 py-1 text-xs font-bold text-emerald-700 border border-emerald-200">
            68.4% Average Item Margin
          </span>
        </div>

        <table className="w-full text-left text-xs">
          <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
            <tr>
              <th className="py-3">Dish Item Name</th>
              <th className="py-3">Category</th>
              <th className="py-3">Units Sold</th>
              <th className="py-3">Gross Revenue</th>
              <th className="py-3">Contribution Margin %</th>
              <th className="py-3">Matrix Classification</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {dishes.map((d) => (
              <tr key={d.id} className="hover:bg-slate-50/60 transition-colors">
                <td className="py-3.5 font-bold text-slate-900">{d.name}</td>
                <td className="py-3.5 text-slate-600">{d.category}</td>
                <td className="py-3.5 font-semibold text-slate-800">{d.units} units</td>
                <td className="py-3.5 font-black text-slate-900">₹{d.revenue.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</td>
                <td className="py-3.5 font-bold text-emerald-600">{d.marginPct}%</td>
                <td className="py-3.5">
                  <span className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-[10px] font-black tracking-wider border ${badgeStyles[d.classification]}`}>
                    {d.classification}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Hourly Sales Velocity Breakdown */}
      <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm space-y-4">
        <div className="flex items-center justify-between border-b border-slate-100 pb-3">
          <h3 className="text-sm font-bold text-slate-900">Hourly Sales Velocity & Labor Productivity</h3>
          <span className="text-xs text-slate-500">Sales per labor hour (SPLH) sync</span>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
          {mockHourly.map((h) => (
            <div key={h.hour} className="rounded-xl bg-slate-50 p-3 border border-slate-200 text-center">
              <span className="text-[11px] font-bold text-slate-500">{h.hour}</span>
              <p className="text-sm font-black text-slate-900 mt-1">₹{h.sales.toLocaleString()}</p>
              <div className="mt-2 text-[10px] text-slate-500 font-medium">
                {h.orders} Orders · <strong className="text-indigo-600">{h.laborPct}% Labor</strong>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
