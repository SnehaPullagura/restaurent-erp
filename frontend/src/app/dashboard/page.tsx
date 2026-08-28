"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import {
  TrendingUp,
  ShoppingBag,
  CircleDollarSign,
  Utensils,
  Clock,
  AlertTriangle,
  ArrowUpRight,
  Plus,
  Store,
  ChefHat,
  Boxes,
  Sparkles,
} from "lucide-react";
import { useAuthStore } from "../../stores/auth-store";

export default function DashboardPage() {
  const { user } = useAuthStore();

  const metrics = [
    {
      title: "Today's Gross Sales",
      value: "₹84,320.00",
      change: "+14.2% vs yesterday",
      isPositive: true,
      icon: CircleDollarSign,
      color: "text-emerald-600 bg-emerald-50 border-emerald-100",
    },
    {
      title: "Total Orders Served",
      value: "148 Orders",
      change: "Average Check: ₹569.70",
      isPositive: true,
      icon: ShoppingBag,
      color: "text-blue-600 bg-blue-50 border-blue-100",
    },
    {
      title: "Theoretical Food Cost %",
      value: "28.4%",
      change: "Target: < 30.0%",
      isPositive: true,
      icon: TrendingUp,
      color: "text-orange-600 bg-orange-50 border-orange-100",
    },
    {
      title: "Average Kitchen Prep Time",
      value: "11.4 mins",
      change: "SLA Target: 15.0 mins",
      isPositive: true,
      icon: Clock,
      color: "text-indigo-600 bg-indigo-50 border-indigo-100",
    },
  ];

  return (
    <div className="space-y-6">
      {/* Welcome Banner */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between rounded-2xl bg-gradient-to-r from-slate-900 via-slate-800 to-slate-900 p-6 text-white shadow-lg">
        <div>
          <div className="flex items-center space-x-2">
            <span className="rounded-md bg-orange-500/20 px-2 py-0.5 text-xs font-bold uppercase tracking-wider text-orange-400 border border-orange-500/30">
              Live Operations
            </span>
            <span className="text-xs text-slate-400">Downtown Flagship Outlet</span>
          </div>
          <h1 className="mt-2 text-2xl font-bold tracking-tight">
            Welcome back, {user ? user.first_name : "Administrator"}
          </h1>
          <p className="mt-1 text-sm text-slate-300">
            Real-time operational health, kitchen throughput, and financial performance.
          </p>
        </div>

        {/* Quick Launch Buttons */}
        <div className="mt-4 sm:mt-0 flex flex-wrap gap-3">
          <Link
            href="/dashboard/pos"
            className="flex items-center space-x-2 rounded-lg bg-orange-600 px-4 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-orange-500 transition-colors"
          >
            <Store className="h-4 w-4" />
            <span>Launch POS</span>
          </Link>
          <Link
            href="/dashboard/kds"
            className="flex items-center space-x-2 rounded-lg bg-slate-800 border border-slate-700 px-4 py-2.5 text-sm font-semibold text-slate-200 hover:bg-slate-700 transition-colors"
          >
            <ChefHat className="h-4 w-4" />
            <span>Open KDS</span>
          </Link>
        </div>
      </div>

      {/* Primary KPI Metrics Grid */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
        {metrics.map((m) => {
          const Icon = m.icon;
          return (
            <div
              key={m.title}
              className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm hover:shadow-md transition-shadow"
            >
              <div className="flex items-center justify-between">
                <span className="text-xs font-semibold uppercase tracking-wider text-slate-500">
                  {m.title}
                </span>
                <div className={`flex h-10 w-10 items-center justify-center rounded-lg border ${m.color}`}>
                  <Icon className="h-5 w-5" />
                </div>
              </div>
              <div className="mt-4">
                <h3 className="text-2xl font-bold text-slate-900 tracking-tight">{m.value}</h3>
                <p className="mt-1 text-xs font-medium text-slate-500">{m.change}</p>
              </div>
            </div>
          );
        })}
      </div>

      {/* Secondary Operational Panels */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
        {/* Table & Floor Status */}
        <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="flex items-center justify-between border-b border-slate-100 pb-4">
            <h3 className="text-base font-bold text-slate-900">Floor & Table Occupancy</h3>
            <Link href="/dashboard/tables" className="text-xs font-semibold text-orange-600 hover:underline">
              View Layout &rarr;
            </Link>
          </div>
          <div className="mt-4 grid grid-cols-2 gap-3">
            <div className="rounded-lg bg-emerald-50 p-3 border border-emerald-100">
              <p className="text-xs text-emerald-800 font-medium">Available Tables</p>
              <p className="text-2xl font-bold text-emerald-900">14 / 24</p>
            </div>
            <div className="rounded-lg bg-amber-50 p-3 border border-amber-100">
              <p className="text-xs text-amber-800 font-medium">Occupied Tables</p>
              <p className="text-2xl font-bold text-amber-900">8 / 24</p>
            </div>
            <div className="rounded-lg bg-blue-50 p-3 border border-blue-100">
              <p className="text-xs text-blue-800 font-medium">Reserved Tables</p>
              <p className="text-2xl font-bold text-blue-900">2 / 24</p>
            </div>
            <div className="rounded-lg bg-slate-50 p-3 border border-slate-200">
              <p className="text-xs text-slate-600 font-medium">Table Turn Rate</p>
              <p className="text-2xl font-bold text-slate-900">3.8x / day</p>
            </div>
          </div>
        </div>

        {/* Live Kitchen KDS Queue */}
        <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="flex items-center justify-between border-b border-slate-100 pb-4">
            <h3 className="text-base font-bold text-slate-900">Live Kitchen Queue</h3>
            <Link href="/dashboard/kds" className="text-xs font-semibold text-orange-600 hover:underline">
              Station View &rarr;
            </Link>
          </div>
          <div className="mt-4 space-y-3">
            <div className="flex items-center justify-between rounded-lg bg-slate-50 p-3 border border-slate-100">
              <div>
                <p className="text-xs font-bold text-slate-900">KOT #1042 · Table T-04</p>
                <p className="text-xs text-slate-500">2x Butter Chicken, 4x Garlic Naan</p>
              </div>
              <span className="rounded-full bg-amber-100 px-2.5 py-0.5 text-xs font-semibold text-amber-800">
                07m : 12s
              </span>
            </div>
            <div className="flex items-center justify-between rounded-lg bg-slate-50 p-3 border border-slate-100">
              <div>
                <p className="text-xs font-bold text-slate-900">KOT #1043 · Table T-09</p>
                <p className="text-xs text-slate-500">1x Paneer Tikka, 1x Veg Biryani</p>
              </div>
              <span className="rounded-full bg-emerald-100 px-2.5 py-0.5 text-xs font-semibold text-emerald-800">
                02m : 45s
              </span>
            </div>
          </div>
        </div>

        {/* AI Operations Assistant Quick Insight */}
        <div className="rounded-xl border border-slate-200 bg-gradient-to-br from-orange-50/50 via-white to-amber-50/50 p-6 shadow-sm border-l-4 border-l-orange-500">
          <div className="flex items-center space-x-2">
            <Sparkles className="h-5 w-5 text-orange-600" />
            <h3 className="text-base font-bold text-slate-900">AI Profit Engine Insight</h3>
          </div>
          <p className="mt-3 text-xs leading-relaxed text-slate-600">
            <strong>Chicken Dum Biryani</strong> generated the highest contribution margin today (<strong>68.4%</strong>), contributing ₹18,400 to gross margin.
          </p>
          <div className="mt-4 rounded-lg bg-white p-3 border border-orange-200/60 shadow-xs">
            <div className="flex items-center space-x-2 text-xs text-amber-900 font-medium">
              <AlertTriangle className="h-4 w-4 text-amber-600 shrink-0" />
              <span>Paneer stock (Warehouse A) will breach reorder level in ~36 hours.</span>
            </div>
          </div>
          <Link
            href="/dashboard/ai"
            className="mt-4 inline-flex items-center text-xs font-bold text-orange-600 hover:text-orange-700"
          >
            Ask AI Operations Assistant &rarr;
          </Link>
        </div>
      </div>
    </div>
  );
}
