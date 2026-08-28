"use client";

import React, { useState } from "react";
import {
  Building2,
  TrendingUp,
  Boxes,
  ArrowLeftRight,
  Plus,
  CheckCircle2,
  Clock,
  ArrowUpRight,
  Sparkles,
  X,
} from "lucide-react";

interface BranchComparison {
  id: string;
  name: string;
  code: string;
  city: string;
  revenue: number;
  orders: number;
  foodCostPct: number;
  wastage: number;
  laborCostPct: number;
  occupancy: number;
}

interface TransferItem {
  id: string;
  transferNo: string;
  fromBranch: string;
  toBranch: string;
  ingredient: string;
  quantity: string;
  status: "INITIATED" | "IN_TRANSIT" | "RECEIVED";
  date: string;
}

const mockBranches: BranchComparison[] = [
  { id: "1", name: "Downtown Flagship Outlet", code: "FLAGSHIP-01", city: "Bengaluru", revenue: 84320.0, orders: 148, foodCostPct: 27.2, wastage: 480.0, laborCostPct: 18.4, occupancy: 78 },
  { id: "2", name: "Indiranagar High Street", code: "IND-02", city: "Bengaluru", revenue: 68450.0, orders: 112, foodCostPct: 28.5, wastage: 620.0, laborCostPct: 19.2, occupancy: 72 },
  { id: "3", name: "Koramangala 5th Block", code: "KOR-03", city: "Bengaluru", revenue: 92100.0, orders: 165, foodCostPct: 26.8, wastage: 390.0, laborCostPct: 17.8, occupancy: 85 },
  { id: "4", name: "Cyber City Hub", code: "CYBER-04", city: "Gurugram", revenue: 74200.0, orders: 130, foodCostPct: 29.1, wastage: 710.0, laborCostPct: 18.9, occupancy: 69 },
];

const mockTransfers: TransferItem[] = [
  { id: "1", transferNo: "TR-202608-101", fromBranch: "Downtown Flagship", toBranch: "Indiranagar High St", ingredient: "Aged Basmati Rice (XXL)", quantity: "50 KG", status: "IN_TRANSIT", date: "Today 11:30 AM" },
  { id: "2", transferNo: "TR-202608-100", fromBranch: "Koramangala 5th Block", toBranch: "Downtown Flagship", ingredient: "Special Saffron Essence", quantity: "5 Liters", status: "RECEIVED", date: "Yesterday" },
];

export default function MultiBranchPage() {
  const [branches, setBranches] = useState<BranchComparison[]>(mockBranches);
  const [transfers, setTransfers] = useState<TransferItem[]>(mockTransfers);
  const [isTransferModalOpen, setIsTransferModalOpen] = useState(false);

  // Transfer form state
  const [fromBranch, setFromBranch] = useState("Downtown Flagship Outlet");
  const [toBranch, setToBranch] = useState("Indiranagar High Street");
  const [ingredient, setIngredient] = useState("Boneless Chicken Breast (20 KG)");

  const totalNetworkRevenue = branches.reduce((sum, b) => sum + b.revenue, 0);
  const totalNetworkOrders = branches.reduce((sum, b) => sum + b.orders, 0);
  const avgNetworkFoodCost = (branches.reduce((sum, b) => sum + b.foodCostPct, 0) / branches.length).toFixed(1);

  const handleCreateTransfer = (e: React.FormEvent) => {
    e.preventDefault();
    const newTr: TransferItem = {
      id: String(Date.now()),
      transferNo: `TR-202608-${Math.floor(1000 + Math.random() * 9000)}`,
      fromBranch: fromBranch.replace(" Outlet", ""),
      toBranch: toBranch.replace(" Outlet", ""),
      ingredient,
      quantity: "20 KG",
      status: "INITIATED",
      date: "Just now",
    };
    setTransfers([newTr, ...transfers]);
    setIsTransferModalOpen(false);
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Multi-Branch HQ Executive Central</h1>
          <p className="text-sm text-slate-500">Cross-branch performance comparison, consolidated rollups, and inter-branch stock transfers.</p>
        </div>
        <button
          onClick={() => setIsTransferModalOpen(true)}
          className="inline-flex items-center space-x-2 rounded-lg bg-orange-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-orange-500 transition-colors"
        >
          <ArrowLeftRight className="h-4 w-4" />
          <span>Initiate Inter-Branch Transfer</span>
        </button>
      </div>

      {/* Network Overview Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Total Network Revenue (Today)</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">₹{totalNetworkRevenue.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</p>
          <span className="text-xs font-medium text-slate-500">{totalNetworkOrders} Orders across 4 outlets</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Average Network Food Cost</span>
          <p className="mt-2 text-2xl font-bold text-emerald-600">{avgNetworkFoodCost}%</p>
          <span className="text-xs font-medium text-slate-500">Target benchmark: 28.0%</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Top Performing Outlet</span>
          <p className="mt-2 text-2xl font-bold text-orange-600">Koramangala 5th Block</p>
          <span className="text-xs font-medium text-slate-500">₹92,100 revenue (85% Occupancy)</span>
        </div>
      </div>

      {/* Cross-Branch Comparative Matrix */}
      <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
        <div className="p-4 border-b border-slate-100 flex items-center justify-between">
          <h3 className="text-sm font-bold text-slate-900">Branch Performance Comparison Matrix</h3>
          <span className="text-xs text-slate-500">Live operational sync</span>
        </div>

        <table className="w-full text-left text-xs">
          <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
            <tr>
              <th className="px-6 py-3.5">Branch / Outlet</th>
              <th className="px-6 py-3.5">Daily Revenue</th>
              <th className="px-6 py-3.5">Orders</th>
              <th className="px-6 py-3.5">Food Cost %</th>
              <th className="px-6 py-3.5">Daily Wastage</th>
              <th className="px-6 py-3.5">Labor Cost %</th>
              <th className="px-6 py-3.5">Table Occupancy</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {branches.map((b) => (
              <tr key={b.id} className="hover:bg-slate-50/60 transition-colors">
                <td className="px-6 py-4 font-semibold text-slate-900">
                  <div className="font-bold">{b.name}</div>
                  <span className="text-[10px] font-mono text-slate-400">{b.code} · {b.city}</span>
                </td>
                <td className="px-6 py-4 font-black text-slate-900">₹{b.revenue.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</td>
                <td className="px-6 py-4 font-semibold text-slate-700">{b.orders} Orders</td>
                <td className="px-6 py-4 font-bold text-emerald-600">{b.foodCostPct}%</td>
                <td className="px-6 py-4 text-rose-600 font-semibold">₹{b.wastage.toFixed(2)}</td>
                <td className="px-6 py-4 text-slate-600">{b.laborCostPct}%</td>
                <td className="px-6 py-4 font-bold text-indigo-700">{b.occupancy}%</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Inter-Branch Stock Transfers Section */}
      <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm space-y-4">
        <div className="flex items-center justify-between border-b border-slate-100 pb-3">
          <div className="flex items-center space-x-2">
            <Boxes className="h-4 w-4 text-orange-600" />
            <h3 className="text-sm font-bold text-slate-900">Active Inter-Branch Stock Transfers</h3>
          </div>
          <span className="text-xs font-semibold text-slate-500">{transfers.length} Transfers Logged</span>
        </div>

        <div className="divide-y divide-slate-100 text-xs">
          {transfers.map((tr) => (
            <div key={tr.id} className="py-3 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
              <div>
                <div className="flex items-center space-x-2 font-mono font-bold text-slate-900">
                  <span>{tr.transferNo}</span>
                  <span className="text-slate-400">·</span>
                  <span className="font-sans text-slate-700">{tr.ingredient} ({tr.quantity})</span>
                </div>
                <p className="mt-0.5 text-[11px] text-slate-500 font-medium">
                  {tr.fromBranch} &rarr; {tr.toBranch} · {tr.date}
                </p>
              </div>

              <div>
                {tr.status === "IN_TRANSIT" ? (
                  <span className="inline-flex items-center space-x-1 rounded-full bg-blue-100 px-2.5 py-0.5 text-[10px] font-bold text-blue-800">
                    <Clock className="h-3 w-3" />
                    <span>IN TRANSIT</span>
                  </span>
                ) : tr.status === "INITIATED" ? (
                  <span className="inline-flex items-center rounded-full bg-amber-100 px-2.5 py-0.5 text-[10px] font-bold text-amber-800">
                    INITIATED
                  </span>
                ) : (
                  <span className="inline-flex items-center space-x-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-[10px] font-bold text-emerald-800">
                    <CheckCircle2 className="h-3 w-3" />
                    <span>RECEIVED & INVENTORIED</span>
                  </span>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* New Transfer Modal */}
      {isTransferModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/60 backdrop-blur-xs p-4">
          <form onSubmit={handleCreateTransfer} className="w-full max-w-md rounded-2xl bg-white p-6 shadow-2xl space-y-4">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3">
              <h3 className="text-base font-bold text-slate-900">Initiate Inter-Branch Transfer</h3>
              <button type="button" onClick={() => setIsTransferModalOpen(false)} className="text-slate-400 hover:text-slate-600">
                <X className="h-5 w-5" />
              </button>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Source Branch (Dispatch From)</label>
              <select
                value={fromBranch}
                onChange={(e) => setFromBranch(e.target.value)}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              >
                {branches.map((b) => (
                  <option key={b.id} value={b.name}>{b.name}</option>
                ))}
              </select>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Destination Branch (Receive At)</label>
              <select
                value={toBranch}
                onChange={(e) => setToBranch(e.target.value)}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              >
                {branches.map((b) => (
                  <option key={b.id} value={b.name}>{b.name}</option>
                ))}
              </select>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Ingredient & Quantity</label>
              <input
                type="text"
                required
                value={ingredient}
                onChange={(e) => setIngredient(e.target.value)}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <button
              type="submit"
              className="mt-4 w-full rounded-xl bg-orange-600 py-2.5 text-xs font-bold text-white shadow-md hover:bg-orange-500"
            >
              Dispatch Transfer & Update Ledger &rarr;
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
