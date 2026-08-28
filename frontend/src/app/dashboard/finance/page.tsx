"use client";

import React, { useState } from "react";
import {
  CircleDollarSign,
  TrendingUp,
  TrendingDown,
  FileSpreadsheet,
  Plus,
  Scale,
  CheckCircle2,
  AlertCircle,
  Building,
  ArrowUpRight,
  ArrowDownRight,
} from "lucide-react";

interface AccountRow {
  code: string;
  name: string;
  type: "ASSET" | "LIABILITY" | "EQUITY" | "REVENUE" | "EXPENSE";
  balance: number;
}

interface JournalRow {
  id: string;
  entryNumber: string;
  date: string;
  description: string;
  debitAccount: string;
  creditAccount: string;
  amount: number;
}

const mockAccounts: AccountRow[] = [
  { code: "1010", name: "Cash on Hand & Register Drawers", type: "ASSET", balance: 42350.0 },
  { code: "1020", name: "HDFC Bank Operating Account", type: "ASSET", balance: 284000.0 },
  { code: "1200", name: "Food & Beverage Inventory Asset", type: "ASSET", balance: 94800.0 },
  { code: "2010", name: "Accounts Payable (Vendors)", type: "LIABILITY", balance: 38400.0 },
  { code: "2100", name: "GST Output Tax Payable", type: "LIABILITY", balance: 14200.0 },
  { code: "4010", name: "Food & Beverage Sales Revenue", type: "REVENUE", balance: 486200.0 },
  { code: "5010", name: "Cost of Goods Sold (COGS)", type: "EXPENSE", balance: 138567.0 },
  { code: "6010", name: "Staff Payroll & Wages", type: "EXPENSE", balance: 89450.0 },
  { code: "6020", name: "Utilities & Gas Cylinder Expense", type: "EXPENSE", balance: 24800.0 },
];

const mockJournals: JournalRow[] = [
  { id: "1", entryNumber: "JE-202608-101", date: "28 Aug 2026", description: "Daily POS Sales Settlement (Dine-in & UPI)", debitAccount: "1020 Bank Operating", creditAccount: "4010 F&B Revenue", amount: 48200.0 },
  { id: "2", entryNumber: "JE-202608-102", date: "28 Aug 2026", description: "Stock Intake from FarmFresh GRN-11", debitAccount: "1200 Inventory Asset", creditAccount: "2010 Accounts Payable", amount: 29400.0 },
  { id: "3", entryNumber: "JE-202608-103", date: "27 Aug 2026", description: "Daily Recipe Stock Depletion COGS", debitAccount: "5010 COGS Expense", creditAccount: "1200 Inventory Asset", amount: 13737.0 },
  { id: "4", entryNumber: "JE-202608-104", date: "26 Aug 2026", description: "Commercial Gas Cylinder Delivery", debitAccount: "6020 Utilities", creditAccount: "1010 Cash Register", amount: 4500.0 },
];

export default function FinancePage() {
  const [activeTab, setActiveTab] = useState<"PNL" | "ACCOUNTS" | "JOURNALS">("PNL");
  const [accounts, setAccounts] = useState<AccountRow[]>(mockAccounts);
  const [journals, setJournals] = useState<JournalRow[]>(mockJournals);

  // P&L Metrics
  const totalRevenue = 486200.0;
  const cogs = 138567.0;
  const grossProfit = totalRevenue - cogs;
  const grossMarginPct = (grossProfit / totalRevenue) * 100;
  const laborExpense = 89450.0;
  const operatingExpense = 24800.0;
  const netOperatingProfit = grossProfit - laborExpense - operatingExpense;
  const netProfitPct = (netOperatingProfit / totalRevenue) * 100;

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Double-Entry Financial Ledger & P&L</h1>
          <p className="text-sm text-slate-500">Real-time General Ledger, automated sales-to-accounting postings, and P&L Statements.</p>
        </div>
      </div>

      {/* Top High-Level Financial Metrics */}
      <div className="grid grid-cols-1 sm:grid-cols-4 gap-5">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Total F&B Revenue</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">₹{totalRevenue.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</p>
          <span className="text-xs font-medium text-slate-500">Gross billed sales</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Gross Margin (Food Profit)</span>
          <p className="mt-2 text-2xl font-bold text-emerald-600">₹{grossProfit.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</p>
          <span className="text-xs font-bold text-emerald-700">{grossMarginPct.toFixed(1)}% Gross Margin</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Total Operating Expenses</span>
          <p className="mt-2 text-2xl font-bold text-rose-600">₹{(laborExpense + operatingExpense).toLocaleString("en-IN", { minimumFractionDigits: 2 })}</p>
          <span className="text-xs font-medium text-slate-500">Payroll + Utilities</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Net Operating Profit</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">₹{netOperatingProfit.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</p>
          <span className="text-xs font-bold text-emerald-600">{netProfitPct.toFixed(1)}% Net Margin</span>
        </div>
      </div>

      {/* Navigation Tabs */}
      <div className="flex rounded-xl bg-slate-100 p-1 w-fit">
        <button
          onClick={() => setActiveTab("PNL")}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeTab === "PNL" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
          }`}
        >
          Profit & Loss Statement (P&L)
        </button>
        <button
          onClick={() => setActiveTab("ACCOUNTS")}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeTab === "ACCOUNTS" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
          }`}
        >
          Chart of Accounts
        </button>
        <button
          onClick={() => setActiveTab("JOURNALS")}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeTab === "JOURNALS" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
          }`}
        >
          General Ledger Journal
        </button>
      </div>

      {/* Tab 1: Real-Time Profit & Loss Statement */}
      {activeTab === "PNL" && (
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-6 max-w-4xl">
          <div className="border-b border-slate-200 pb-4 flex items-center justify-between">
            <div>
              <h2 className="text-lg font-bold text-slate-900">Monthly Profit & Loss Statement</h2>
              <p className="text-xs text-slate-500">Period: August 2026 · Downtown Flagship Outlet</p>
            </div>
            <span className="rounded-full bg-emerald-100 px-3 py-1 text-xs font-black text-emerald-800">
              AUDITED BALANCED
            </span>
          </div>

          <div className="space-y-4 text-xs">
            {/* Revenue */}
            <div>
              <div className="flex justify-between py-2 border-b border-slate-100 font-bold text-slate-900 uppercase tracking-wider">
                <span>1. Operating Revenue</span>
                <span>Amount (₹)</span>
              </div>
              <div className="flex justify-between py-2 text-slate-700">
                <span className="pl-4">Food & Beverage Dine-in / Takeaway Sales</span>
                <span className="font-semibold">₹{totalRevenue.toFixed(2)}</span>
              </div>
              <div className="flex justify-between py-2 border-t border-slate-100 font-black text-slate-900 bg-slate-50 px-3 rounded-lg">
                <span>Total Net Revenue</span>
                <span>₹{totalRevenue.toFixed(2)}</span>
              </div>
            </div>

            {/* COGS */}
            <div>
              <div className="flex justify-between py-2 border-b border-slate-100 font-bold text-slate-900 uppercase tracking-wider">
                <span>2. Cost of Goods Sold (COGS)</span>
                <span>Amount (₹)</span>
              </div>
              <div className="flex justify-between py-2 text-slate-700">
                <span className="pl-4">Recipe Raw Material Consumption</span>
                <span className="font-semibold text-rose-600">₹{cogs.toFixed(2)}</span>
              </div>
              <div className="flex justify-between py-2 border-t border-slate-100 font-black text-emerald-700 bg-emerald-50 px-3 rounded-lg">
                <span>Gross Profit (Revenue - COGS)</span>
                <span>₹{grossProfit.toFixed(2)} ({grossMarginPct.toFixed(1)}%)</span>
              </div>
            </div>

            {/* Operating Expenses */}
            <div>
              <div className="flex justify-between py-2 border-b border-slate-100 font-bold text-slate-900 uppercase tracking-wider">
                <span>3. Operating & Labor Expenses</span>
                <span>Amount (₹)</span>
              </div>
              <div className="flex justify-between py-2 text-slate-700">
                <span className="pl-4">Staff Payroll & Kitchen Wages</span>
                <span className="font-semibold text-rose-600">₹{laborExpense.toFixed(2)}</span>
              </div>
              <div className="flex justify-between py-2 text-slate-700">
                <span className="pl-4">Utilities, Gas & Supplies</span>
                <span className="font-semibold text-rose-600">₹{operatingExpense.toFixed(2)}</span>
              </div>
              <div className="flex justify-between py-2 border-t border-slate-100 font-black text-rose-700 bg-rose-50 px-3 rounded-lg">
                <span>Total Operating Expenses</span>
                <span>₹{(laborExpense + operatingExpense).toFixed(2)}</span>
              </div>
            </div>

            {/* Net Operating Profit */}
            <div className="pt-4 border-t-2 border-slate-900">
              <div className="flex justify-between py-3 font-black text-base text-slate-900 bg-slate-900 text-white px-4 rounded-xl">
                <span>Net Operating Profit (EBITDA)</span>
                <span className="text-emerald-400">₹{netOperatingProfit.toFixed(2)} ({netProfitPct.toFixed(1)}%)</span>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Tab 2: Chart of Accounts */}
      {activeTab === "ACCOUNTS" && (
        <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
              <tr>
                <th className="px-6 py-3.5">Account Code</th>
                <th className="px-6 py-3.5">Account Name</th>
                <th className="px-6 py-3.5">Classification</th>
                <th className="px-6 py-3.5 text-right">Current Ledger Balance (₹)</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {accounts.map((acc) => (
                <tr key={acc.code} className="hover:bg-slate-50/60 transition-colors">
                  <td className="px-6 py-4 font-mono font-bold text-slate-900">{acc.code}</td>
                  <td className="px-6 py-4 font-semibold text-slate-800">{acc.name}</td>
                  <td className="px-6 py-4">
                    <span className="rounded bg-slate-100 px-2 py-0.5 text-[10px] font-bold text-slate-700">
                      {acc.type}
                    </span>
                  </td>
                  <td className="px-6 py-4 text-right font-black text-slate-900">
                    ₹{acc.balance.toLocaleString("en-IN", { minimumFractionDigits: 2 })}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* Tab 3: General Ledger Journal */}
      {activeTab === "JOURNALS" && (
        <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
              <tr>
                <th className="px-6 py-3.5">Entry #</th>
                <th className="px-6 py-3.5">Date</th>
                <th className="px-6 py-3.5">Description</th>
                <th className="px-6 py-3.5">Debit Account</th>
                <th className="px-6 py-3.5">Credit Account</th>
                <th className="px-6 py-3.5 text-right">Balanced Amount (₹)</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {journals.map((je) => (
                <tr key={je.id} className="hover:bg-slate-50/60 transition-colors">
                  <td className="px-6 py-4 font-mono font-bold text-slate-900">{je.entryNumber}</td>
                  <td className="px-6 py-4 text-slate-500">{je.date}</td>
                  <td className="px-6 py-4 font-semibold text-slate-800">{je.description}</td>
                  <td className="px-6 py-4 text-emerald-700 font-semibold">{je.debitAccount}</td>
                  <td className="px-6 py-4 text-rose-700 font-semibold">{je.creditAccount}</td>
                  <td className="px-6 py-4 text-right font-black text-slate-900">
                    ₹{je.amount.toLocaleString("en-IN", { minimumFractionDigits: 2 })}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
