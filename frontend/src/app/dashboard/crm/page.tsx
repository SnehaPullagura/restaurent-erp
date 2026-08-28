"use client";

import React, { useState } from "react";
import {
  Users,
  Search,
  Plus,
  Star,
  Award,
  CircleDollarSign,
  Calendar,
  Gift,
  Heart,
  Phone,
  Mail,
  X,
  CheckCircle2,
} from "lucide-react";

interface CustomerRow {
  id: string;
  name: string;
  phone: string;
  email: string;
  tier: "PLATINUM" | "GOLD" | "SILVER";
  points: number;
  visits: number;
  totalSpent: number;
  avgCheck: number;
  preferences: string;
}

const mockCustomers: CustomerRow[] = [
  { id: "1", name: "Ananya Deshmukh", phone: "+91 98201 23456", email: "ananya.d@example.com", tier: "PLATINUM", points: 3420, visits: 28, totalSpent: 48600.0, avgCheck: 1735.0, preferences: "Non-Veg, Mild Spice, Likes Corner Table" },
  { id: "2", name: "Vikram Malhotra", phone: "+91 98450 67890", email: "vikram.m@example.com", tier: "GOLD", points: 1250, visits: 14, totalSpent: 22400.0, avgCheck: 1600.0, preferences: "Strict Vegetarian, Nut Allergy" },
  { id: "3", name: "Rohan & Sneha Kapoor", phone: "+91 99002 33445", email: "rohan.k@example.com", tier: "GOLD", points: 890, visits: 9, totalSpent: 16800.0, avgCheck: 1866.0, preferences: "Likes Mocktails & Desserts" },
  { id: "4", name: "Pooja Hegde", phone: "+91 97411 55667", email: "pooja.h@example.com", tier: "SILVER", points: 320, visits: 4, totalSpent: 5400.0, avgCheck: 1350.0, preferences: "Gluten-Free Preferable" },
];

export default function CrmPage() {
  const [customers, setCustomers] = useState<CustomerRow[]>(mockCustomers);
  const [searchQuery, setSearchQuery] = useState("");
  const [isNewCustModalOpen, setIsNewCustModalOpen] = useState(false);

  // Form state
  const [name, setName] = useState("");
  const [phone, setPhone] = useState("");
  const [email, setEmail] = useState("");
  const [preferences, setPreferences] = useState("");

  const tierBadges = {
    PLATINUM: "bg-purple-100 text-purple-800 border-purple-200",
    GOLD: "bg-amber-100 text-amber-800 border-amber-200",
    SILVER: "bg-slate-100 text-slate-700 border-slate-200",
  };

  const handleCreateCustomer = (e: React.FormEvent) => {
    e.preventDefault();
    const newCust: CustomerRow = {
      id: String(Date.now()),
      name,
      phone,
      email,
      tier: "SILVER",
      points: 50, // Welcome bonus points
      visits: 1,
      totalSpent: 0.0,
      avgCheck: 0.0,
      preferences: preferences || "Standard",
    };
    setCustomers([newCust, ...customers]);
    setIsNewCustModalOpen(false);
  };

  const filteredCustomers = customers.filter(
    (c) =>
      c.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
      c.phone.includes(searchQuery)
  );

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Guest CRM & Loyalty Rewards</h1>
          <p className="text-sm text-slate-500">360-degree guest profiles, RFM spending frequency, dietary preferences, and points ledger.</p>
        </div>
        <button
          onClick={() => setIsNewCustModalOpen(true)}
          className="inline-flex items-center space-x-2 rounded-lg bg-orange-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-orange-500 transition-colors"
        >
          <Plus className="h-4 w-4" />
          <span>Register Guest Profile</span>
        </button>
      </div>

      {/* Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Enrolled Loyalty Members</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">{customers.length} Guests</p>
          <span className="text-xs font-medium text-slate-500">68% Repeat visit rate</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Total Points Outstanding</span>
          <p className="mt-2 text-2xl font-bold text-purple-600">5,880 Pts</p>
          <span className="text-xs font-medium text-slate-500">Valued at ₹588.00 in bill redemption</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Avg Lifetime Spend (Top Tier)</span>
          <p className="mt-2 text-2xl font-bold text-emerald-600">₹48,600.00</p>
          <span className="text-xs font-medium text-slate-500">Platinum members spend 3.2x more</span>
        </div>
      </div>

      {/* Search Bar */}
      <div className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
        <div className="relative w-full sm:w-80">
          <Search className="absolute left-3 top-2.5 h-4 w-4 text-slate-400" />
          <input
            type="text"
            placeholder="Search guest by name or phone..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full rounded-lg border border-slate-200 bg-slate-50 pl-9 pr-3 py-2 text-xs text-slate-800 focus:border-orange-500 focus:bg-white focus:outline-none"
          />
        </div>
      </div>

      {/* Guest Profiles Table */}
      <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="w-full text-left text-xs">
          <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
            <tr>
              <th className="px-6 py-3.5">Guest Information</th>
              <th className="px-6 py-3.5">Loyalty Tier</th>
              <th className="px-6 py-3.5">Points Balance</th>
              <th className="px-6 py-3.5">Visits</th>
              <th className="px-6 py-3.5">Total Spent</th>
              <th className="px-6 py-3.5">Preferences & Notes</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {filteredCustomers.map((cust) => (
              <tr key={cust.id} className="hover:bg-slate-50/60 transition-colors">
                <td className="px-6 py-4 font-semibold text-slate-900">
                  <div className="font-bold">{cust.name}</div>
                  <div className="text-[11px] text-slate-500">{cust.phone} · {cust.email}</div>
                </td>
                <td className="px-6 py-4">
                  <span className={`inline-flex items-center space-x-1 rounded-full px-2.5 py-0.5 text-[10px] font-bold border ${tierBadges[cust.tier]}`}>
                    <Award className="h-3 w-3" />
                    <span>{cust.tier}</span>
                  </span>
                </td>
                <td className="px-6 py-4 font-black text-purple-700">{cust.points} Pts</td>
                <td className="px-6 py-4 text-slate-600 font-medium">{cust.visits} Visits</td>
                <td className="px-6 py-4 font-black text-slate-900">₹{cust.totalSpent.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</td>
                <td className="px-6 py-4 text-slate-500 font-medium">{cust.preferences}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Register Customer Modal */}
      {isNewCustModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/60 backdrop-blur-xs p-4">
          <form onSubmit={handleCreateCustomer} className="w-full max-w-md rounded-2xl bg-white p-6 shadow-2xl space-y-4">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3">
              <h3 className="text-base font-bold text-slate-900">Register Guest Profile</h3>
              <button type="button" onClick={() => setIsNewCustModalOpen(false)} className="text-slate-400 hover:text-slate-600">
                <X className="h-5 w-5" />
              </button>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Full Name</label>
              <input
                type="text"
                required
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="e.g. Priya Sharma"
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Mobile Phone Number</label>
              <input
                type="tel"
                required
                value={phone}
                onChange={(e) => setPhone(e.target.value)}
                placeholder="+91 98765 43210"
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Email Address (Optional)</label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="priya@example.com"
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Dietary Preferences / Notes</label>
              <input
                type="text"
                value={preferences}
                onChange={(e) => setPreferences(e.target.value)}
                placeholder="e.g. Jain Vegetarian, Anniversary on 14th Feb"
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <button
              type="submit"
              className="mt-4 w-full rounded-xl bg-orange-600 py-2.5 text-xs font-bold text-white shadow-md hover:bg-orange-500"
            >
              Enroll Member & Grant 50 Welcome Points &rarr;
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
