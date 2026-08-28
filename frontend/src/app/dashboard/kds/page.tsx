"use client";

import React, { useState } from "react";
import {
  ChefHat,
  Clock,
  CheckCircle2,
  AlertTriangle,
  Play,
  Check,
  RotateCcw,
  Sparkles,
  Flame,
  Filter,
} from "lucide-react";

interface KdsItem {
  id: string;
  name: string;
  quantity: number;
  modifiers?: string;
  notes?: string;
  isReady?: boolean;
}

interface KdsTicket {
  id: string;
  kotNumber: string;
  tableName: string;
  serverName: string;
  station: string;
  priority: "NORMAL" | "HIGH" | "RUSH";
  status: "NEW" | "PREPARING" | "READY" | "SERVED";
  elapsedMinutes: number;
  targetMinutes: number;
  items: KdsItem[];
}

const mockKdsTickets: KdsTicket[] = [
  {
    id: "1",
    kotNumber: "KOT-1042",
    tableName: "Table T-03",
    serverName: "Sarah M.",
    station: "Curry & Gravy",
    priority: "RUSH",
    status: "PREPARING",
    elapsedMinutes: 16,
    targetMinutes: 15,
    items: [
      { id: "1", name: "Murgh Makhani (Butter Chicken)", quantity: 2, modifiers: "Extra Butter", notes: "Make it mild spicy" },
      { id: "2", name: "Paneer Butter Masala", quantity: 1, modifiers: "Less Cream" },
    ],
  },
  {
    id: "2",
    kotNumber: "KOT-1043",
    tableName: "Table T-07",
    serverName: "Alex K.",
    station: "Grill & Tandoor",
    priority: "NORMAL",
    status: "PREPARING",
    elapsedMinutes: 9,
    targetMinutes: 12,
    items: [
      { id: "3", name: "Tandoori Chicken Tikka", quantity: 2, modifiers: "With Mint Chutney" },
      { id: "4", name: "Paneer Tikka Shashlik", quantity: 1 },
    ],
  },
  {
    id: "3",
    kotNumber: "KOT-1044",
    tableName: "Takeaway #04",
    serverName: "Online Direct",
    station: "Biryani & Rice",
    priority: "HIGH",
    status: "NEW",
    elapsedMinutes: 3,
    targetMinutes: 15,
    items: [
      { id: "5", name: "Dum Gosht Biryani", quantity: 2, modifiers: "Extra Raita" },
      { id: "6", name: "Gulab Jamun with Rabri", quantity: 2 },
    ],
  },
  {
    id: "4",
    kotNumber: "KOT-1045",
    tableName: "Table T-01",
    serverName: "Sarah M.",
    station: "Bakery & Breads",
    priority: "NORMAL",
    status: "READY",
    elapsedMinutes: 8,
    targetMinutes: 10,
    items: [
      { id: "7", name: "Garlic Butter Naan", quantity: 4, isReady: true },
      { id: "8", name: "Tandoori Roti (Butter)", quantity: 2, isReady: true },
    ],
  },
];

export default function KdsPage() {
  const [tickets, setTickets] = useState<KdsTicket[]>(mockKdsTickets);
  const [selectedStation, setSelectedStation] = useState<string>("ALL");

  const stations = ["ALL", "Curry & Gravy", "Grill & Tandoor", "Biryani & Rice", "Bakery & Breads"];

  const bumpTicket = (ticketId: string) => {
    setTickets((prev) =>
      prev
        .map((t) => {
          if (t.id !== ticketId) return t;
          if (t.status === "NEW") return { ...t, status: "PREPARING" as const };
          if (t.status === "PREPARING") return { ...t, status: "READY" as const };
          if (t.status === "READY") return { ...t, status: "SERVED" as const };
          return t;
        })
        .filter((t) => t.status !== "SERVED")
    );
  };

  const filteredTickets = tickets.filter((t) => {
    if (selectedStation !== "ALL" && t.station !== selectedStation) return false;
    return true;
  });

  return (
    <div className="space-y-6">
      {/* KDS Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div className="flex items-center space-x-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-orange-600 text-white shadow-md shadow-orange-600/30">
            <ChefHat className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Kitchen Display System (KDS)</h1>
            <p className="text-sm text-slate-500">Real-time station ticket routing, preparation countdown timers, and bump bar.</p>
          </div>
        </div>

        {/* Station Tabs */}
        <div className="flex flex-wrap items-center gap-2 rounded-xl bg-slate-200/80 p-1.5 border border-slate-200">
          {stations.map((st) => (
            <button
              key={st}
              onClick={() => setSelectedStation(st)}
              className={`rounded-lg px-3 py-1.5 text-xs font-bold transition-all ${
                selectedStation === st ? "bg-white text-slate-900 shadow-sm" : "text-slate-600 hover:text-slate-900"
              }`}
            >
              {st}
            </button>
          ))}
        </div>
      </div>

      {/* Ticket Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-5">
        {filteredTickets.map((ticket) => {
          const isDelayed = ticket.elapsedMinutes > ticket.targetMinutes;
          const isWarning = ticket.elapsedMinutes >= ticket.targetMinutes - 3 && !isDelayed;

          return (
            <div
              key={ticket.id}
              className={`flex flex-col justify-between rounded-2xl border-2 bg-white shadow-sm transition-all overflow-hidden ${
                isDelayed
                  ? "border-rose-400 ring-2 ring-rose-400/20"
                  : isWarning
                  ? "border-amber-400"
                  : ticket.status === "READY"
                  ? "border-emerald-400 bg-emerald-50/10"
                  : "border-slate-200"
              }`}
            >
              {/* Ticket Card Header */}
              <div
                className={`p-4 text-white flex items-center justify-between ${
                  isDelayed
                    ? "bg-rose-600"
                    : isWarning
                    ? "bg-amber-600"
                    : ticket.status === "READY"
                    ? "bg-emerald-600"
                    : "bg-slate-900"
                }`}
              >
                <div>
                  <span className="text-xs font-black uppercase tracking-wider opacity-90">{ticket.kotNumber}</span>
                  <h3 className="text-base font-extrabold tracking-tight">{ticket.tableName}</h3>
                </div>

                <div className="text-right">
                  <div className="flex items-center space-x-1 justify-end text-xs font-black">
                    <Clock className="h-3.5 w-3.5" />
                    <span>
                      {ticket.elapsedMinutes}m / {ticket.targetMinutes}m
                    </span>
                  </div>
                  <span className="text-[10px] font-bold opacity-80 uppercase tracking-wider">
                    {ticket.priority} PRIORITY
                  </span>
                </div>
              </div>

              {/* Station Tag & Server Info */}
              <div className="px-4 py-2 bg-slate-50 border-b border-slate-100 flex items-center justify-between text-[11px] font-semibold text-slate-500">
                <span>Station: <strong className="text-slate-800">{ticket.station}</strong></span>
                <span>Server: <strong className="text-slate-800">{ticket.serverName}</strong></span>
              </div>

              {/* Order Items List */}
              <div className="flex-1 p-4 divide-y divide-slate-100 space-y-2.5">
                {ticket.items.map((item) => (
                  <div key={item.id} className="pt-2 first:pt-0">
                    <div className="flex items-start justify-between gap-2">
                      <div className="flex items-start space-x-2">
                        <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded bg-slate-900 text-xs font-bold text-white">
                          {item.quantity}
                        </span>
                        <div>
                          <p className="text-xs font-bold text-slate-900">{item.name}</p>
                          {item.modifiers && (
                            <p className="text-[11px] font-medium text-orange-600">{item.modifiers}</p>
                          )}
                          {item.notes && (
                            <p className="text-[11px] italic text-slate-500 font-medium">"{item.notes}"</p>
                          )}
                        </div>
                      </div>
                    </div>
                  </div>
                ))}
              </div>

              {/* Action Bump Button */}
              <div className="p-3 bg-slate-50 border-t border-slate-100">
                <button
                  onClick={() => bumpTicket(ticket.id)}
                  className={`w-full py-2.5 rounded-xl text-xs font-bold text-white shadow-sm flex items-center justify-center space-x-1.5 transition-colors ${
                    ticket.status === "NEW"
                      ? "bg-slate-900 hover:bg-slate-800"
                      : ticket.status === "PREPARING"
                      ? "bg-orange-600 hover:bg-orange-500"
                      : "bg-emerald-600 hover:bg-emerald-500"
                  }`}
                >
                  {ticket.status === "NEW" && (
                    <>
                      <Play className="h-3.5 w-3.5 fill-current" />
                      <span>Start Preparation</span>
                    </>
                  )}
                  {ticket.status === "PREPARING" && (
                    <>
                      <Check className="h-4 w-4" />
                      <span>Mark All Ready</span>
                    </>
                  )}
                  {ticket.status === "READY" && (
                    <>
                      <CheckCircle2 className="h-4 w-4" />
                      <span>Bump / Served &rarr;</span>
                    </>
                  )}
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
