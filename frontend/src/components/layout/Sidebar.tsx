"use client";

import React from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard,
  Store,
  Grid,
  ChefHat,
  Boxes,
  Truck,
  Users,
  CalendarDays,
  CircleDollarSign,
  Building2,
  BarChart3,
  Bot,
  Settings,
  ShieldCheck,
} from "lucide-react";

interface NavItem {
  name: string;
  href: string;
  icon: React.ComponentType<{ className?: string }>;
  badge?: string;
}

const navigation: NavItem[] = [
  { name: "Executive Dashboard", href: "/dashboard", icon: LayoutDashboard },
  { name: "Point of Sale (POS)", href: "/dashboard/pos", icon: Store },
  { name: "Floor & Tables", href: "/dashboard/tables", icon: Grid },
  { name: "Kitchen Display (KDS)", href: "/dashboard/kds", icon: ChefHat },
  { name: "Menu & Recipes (BOM)", href: "/dashboard/menu", icon: Settings },
  { name: "Ledger Inventory", href: "/dashboard/inventory", icon: Boxes },
  { name: "Procurement & POs", href: "/dashboard/procurement", icon: Truck },
  { name: "Guest CRM & Loyalty", href: "/dashboard/crm", icon: Users },
  { name: "Reservations", href: "/dashboard/reservations", icon: CalendarDays },
  { name: "Workforce & Payroll", href: "/dashboard/workforce", icon: Users },
  { name: "General Ledger & P&L", href: "/dashboard/finance", icon: CircleDollarSign },
  { name: "Multi-Branch HQ", href: "/dashboard/multibranch", icon: Building2 },
  { name: "BI & Reporting", href: "/dashboard/reports", icon: BarChart3 },
  { name: "AI Restaurant Engine", href: "/dashboard/ai", icon: Bot, badge: "AI" },
  { name: "Security & Audit", href: "/dashboard/audit", icon: ShieldCheck },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="flex flex-col w-64 shrink-0 bg-slate-900 border-r border-slate-800 text-slate-300">
      {/* Brand Header */}
      <div className="flex items-center space-x-3 px-6 py-5 border-b border-slate-800">
        <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-orange-600 text-white font-bold shadow-md shadow-orange-600/30">
          R
        </div>
        <div>
          <h1 className="text-base font-bold text-white tracking-tight">RestaurantOS</h1>
          <p className="text-xs text-orange-400 font-medium">Enterprise ERP</p>
        </div>
      </div>

      {/* Navigation Links */}
      <nav className="flex-1 overflow-y-auto px-3 py-4 space-y-1">
        {navigation.map((item) => {
          const isActive = pathname === item.href;
          const Icon = item.icon;
          return (
            <Link
              key={item.name}
              href={item.href}
              className={`flex items-center justify-between px-3 py-2.5 rounded-lg text-sm font-medium transition-colors ${
                isActive
                  ? "bg-orange-600 text-white shadow-sm"
                  : "text-slate-400 hover:bg-slate-800 hover:text-white"
              }`}
            >
              <div className="flex items-center space-x-3">
                <Icon className={`h-4 w-4 ${isActive ? "text-white" : "text-slate-400"}`} />
                <span>{item.name}</span>
              </div>
              {item.badge && (
                <span className="rounded bg-orange-500/20 px-1.5 py-0.5 text-[10px] font-bold tracking-wider text-orange-400 border border-orange-500/30">
                  {item.badge}
                </span>
              )}
            </Link>
          );
        })}
      </nav>

      {/* System Status Footer */}
      <div className="p-4 border-t border-slate-800 bg-slate-950/50">
        <div className="flex items-center space-x-2">
          <span className="h-2 w-2 rounded-full bg-emerald-500 animate-pulse"></span>
          <span className="text-xs font-medium text-slate-400">Database & Redis Online</span>
        </div>
        <p className="mt-1 text-[11px] text-slate-400">v1.0.0 · Modular Monolith</p>
      </div>
    </aside>
  );
}
