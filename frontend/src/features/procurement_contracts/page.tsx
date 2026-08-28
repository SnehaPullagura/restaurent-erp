"use client";

import React, { useState } from "react";
import {
  Layers, Plus, RefreshCw, Search, Filter, ShieldCheck,
  TrendingUp, AlertTriangle, FileText, Download, CheckCircle, Clock
} from "lucide-react";

interface ProcurementContractsItem {
  id: string;
  name: string;
  code: string;
  category: string;
  status: string;
  base_value: number;
  rate_factor: number;
  variance_threshold: number;
  created_at: string;
}

export default function ProcurementContractsManagementView() {
  const [items, setItems] = useState<ProcurementContractsItem[]>([
    {
      id: "ent-101",
      name: "Default Procurement Contracts & 3-Way Matching Standard Protocol",
      code: "PROCUR-STD-01",
      category: "CORE_OPS",
      status: "ACTIVE",
      base_value: 12500.0,
      rate_factor: 1.05,
      variance_threshold: 3.5,
      created_at: new Date().toISOString(),
    },
    {
      id: "ent-102",
      name: "High-Priority Procurement Contracts & 3-Way Matching Profile",
      code: "PROCUR-PRI-02",
      category: "EXPRESS",
      status: "ACTIVE",
      base_value: 48900.0,
      rate_factor: 1.15,
      variance_threshold: 2.0,
      created_at: new Date().toISOString(),
    },
  ]);

  const [searchQuery, setSearchQuery] = useState("");
  const [selectedCategory, setSelectedCategory] = useState("ALL");
  const [isCreateModalOpen, setIsCreateModalOpen] = useState(false);

  const filteredItems = items.filter((item) => {
    const matchSearch = item.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
                        item.code.toLowerCase().includes(searchQuery.toLowerCase());
    const matchCat = selectedCategory === "ALL" || item.category === selectedCategory;
    return matchSearch && matchCat;
  });

  const totalValue = items.reduce((acc, curr) => acc + curr.base_value, 0);

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <h1 className="text-2xl font-bold text-slate-100 flex items-center gap-2">
            <Layers className="w-6 h-6 text-orange-500" />
            Procurement Contracts & 3-Way Matching
          </h1>
          <p className="text-sm text-slate-400 mt-1">
            Enterprise management console, rules configuration, and real-time execution ledger.
          </p>
        </div>

        <div className="flex items-center gap-3">
          <button
            onClick={() => setIsCreateModalOpen(true)}
            className="flex items-center gap-2 px-4 py-2 bg-orange-600 hover:bg-orange-700 text-white text-sm font-medium rounded-lg shadow-sm transition"
          >
            <Plus className="w-4 h-4" />
            Add Entity
          </button>
          <button className="flex items-center gap-2 px-3 py-2 bg-slate-800 hover:bg-slate-700 text-slate-200 text-sm font-medium rounded-lg border border-slate-700 transition">
            <Download className="w-4 h-4" />
            Export CSV
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
          <div className="flex items-center justify-between text-slate-400 text-sm">
            <span>Total Active Entities</span>
            <Layers className="w-4 h-4 text-orange-400" />
          </div>
          <p className="text-2xl font-bold text-slate-100 mt-2">{items.length}</p>
          <span className="text-xs text-emerald-400 flex items-center gap-1 mt-1">
            <TrendingUp className="w-3 h-3" /> 100% operational
          </span>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
          <div className="flex items-center justify-between text-slate-400 text-sm">
            <span>Cumulative Value</span>
            <TrendingUp className="w-4 h-4 text-emerald-400" />
          </div>
          <p className="text-2xl font-bold text-slate-100 mt-2">₹{totalValue.toLocaleString()}</p>
          <span className="text-xs text-slate-400 mt-1">Across all branches</span>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
          <div className="flex items-center justify-between text-slate-400 text-sm">
            <span>Avg Variance Tolerance</span>
            <AlertTriangle className="w-4 h-4 text-amber-400" />
          </div>
          <p className="text-2xl font-bold text-slate-100 mt-2">2.75%</p>
          <span className="text-xs text-emerald-400 mt-1">Within optimal limits</span>
        </div>

        <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
          <div className="flex items-center justify-between text-slate-400 text-sm">
            <span>Audit Integrity</span>
            <ShieldCheck className="w-4 h-4 text-blue-400" />
          </div>
          <p className="text-2xl font-bold text-slate-100 mt-2">SHA-256</p>
          <span className="text-xs text-blue-400 mt-1">Immutable Hash Chain</span>
        </div>
      </div>

      <div className="flex flex-col md:flex-row items-center justify-between gap-4 bg-slate-900/60 p-4 rounded-xl border border-slate-800">
        <div className="relative w-full md:w-96">
          <Search className="w-4 h-4 absolute left-3 top-3 text-slate-500" />
          <input
            type="text"
            placeholder="Search by name or code..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full pl-9 pr-4 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500"
          />
        </div>

        <div className="flex items-center gap-3 w-full md:w-auto">
          <select
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            className="px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-300 focus:outline-none focus:border-orange-500"
          >
            <option value="ALL">All Categories</option>
            <option value="CORE_OPS">Core Operations</option>
            <option value="EXPRESS">Express Priority</option>
            <option value="SPECIALIZED">Specialized</option>
          </select>
        </div>
      </div>

      <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-sm">
        <table className="w-full text-left text-sm text-slate-300">
          <thead className="bg-slate-950/80 text-xs uppercase text-slate-400 border-b border-slate-800 font-semibold tracking-wider">
            <tr>
              <th className="px-6 py-3">Code & Name</th>
              <th className="px-6 py-3">Category</th>
              <th className="px-6 py-3">Status</th>
              <th className="px-6 py-3">Base Value</th>
              <th className="px-6 py-3">Rate Factor</th>
              <th className="px-6 py-3">Tolerance</th>
              <th className="px-6 py-3 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800">
            {filteredItems.map((item) => (
              <tr key={item.id} className="hover:bg-slate-800/40 transition">
                <td className="px-6 py-4">
                  <div className="font-medium text-slate-100">{item.name}</div>
                  <div className="text-xs text-slate-500 font-mono mt-0.5">{item.code}</div>
                </td>
                <td className="px-6 py-4">
                  <span className="px-2.5 py-1 bg-slate-800 text-slate-300 rounded text-xs border border-slate-700">
                    {item.category}
                  </span>
                </td>
                <td className="px-6 py-4">
                  <span className="inline-flex items-center gap-1.5 px-2.5 py-1 bg-emerald-500/10 text-emerald-400 rounded-full text-xs font-medium border border-emerald-500/20">
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
                    {item.status}
                  </span>
                </td>
                <td className="px-6 py-4 font-mono text-slate-200">
                  ₹{item.base_value.toLocaleString()}
                </td>
                <td className="px-6 py-4 font-mono text-slate-300">
                  {item.rate_factor}x
                </td>
                <td className="px-6 py-4 font-mono text-slate-300">
                  ±{item.variance_threshold}%
                </td>
                <td className="px-6 py-4 text-right">
                  <button className="text-orange-400 hover:text-orange-300 text-xs font-medium">
                    Configure
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
