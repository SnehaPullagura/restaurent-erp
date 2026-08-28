"use client";

import React, { useState } from "react";
import { Grid, Plus, Users, QrCode, Sparkles, Filter, CheckCircle2, Clock, Ban } from "lucide-react";

interface TableItem {
  id: string;
  number: string;
  section: string;
  capacity: number;
  status: "AVAILABLE" | "OCCUPIED" | "RESERVED" | "CLEANING" | "OUT_OF_SERVICE";
  currentServer?: string;
  guestCount?: number;
  timeSeated?: string;
}

const mockTables: TableItem[] = [
  { id: "1", number: "T-01", section: "Main Dining", capacity: 4, status: "AVAILABLE" },
  { id: "2", number: "T-02", section: "Main Dining", capacity: 2, status: "OCCUPIED", currentServer: "Alex", guestCount: 2, timeSeated: "42 mins" },
  { id: "3", number: "T-03", section: "Main Dining", capacity: 6, status: "OCCUPIED", currentServer: "Sarah", guestCount: 5, timeSeated: "18 mins" },
  { id: "4", number: "T-04", section: "Main Dining", capacity: 4, status: "RESERVED", timeSeated: "19:30" },
  { id: "5", number: "T-05", section: "Main Dining", capacity: 4, status: "CLEANING" },
  { id: "6", number: "P-01", section: "Patio Garden", capacity: 4, status: "AVAILABLE" },
  { id: "7", number: "P-02", section: "Patio Garden", capacity: 2, status: "OCCUPIED", currentServer: "Alex", guestCount: 2, timeSeated: "25 mins" },
  { id: "8", number: "V-01", section: "VIP Lounge", capacity: 8, status: "AVAILABLE" },
];

export default function TablesPage() {
  const [tables, setTables] = useState<TableItem[]>(mockTables);
  const [filterSection, setFilterSection] = useState<string>("ALL");
  const [filterStatus, setFilterStatus] = useState<string>("ALL");

  const statusColors = {
    AVAILABLE: "bg-emerald-50 text-emerald-700 border-emerald-200 hover:border-emerald-300",
    OCCUPIED: "bg-amber-50 text-amber-800 border-amber-300 hover:border-amber-400",
    RESERVED: "bg-blue-50 text-blue-700 border-blue-200 hover:border-blue-300",
    CLEANING: "bg-purple-50 text-purple-700 border-purple-200 hover:border-purple-300",
    OUT_OF_SERVICE: "bg-slate-100 text-slate-500 border-slate-200 hover:border-slate-300",
  };

  const statusBadges = {
    AVAILABLE: "bg-emerald-100 text-emerald-800",
    OCCUPIED: "bg-amber-100 text-amber-800",
    RESERVED: "bg-blue-100 text-blue-800",
    CLEANING: "bg-purple-100 text-purple-800",
    OUT_OF_SERVICE: "bg-slate-200 text-slate-700",
  };

  const toggleStatus = (id: string) => {
    setTables((prev) =>
      prev.map((t) => {
        if (t.id !== id) return t;
        const nextStatus: Record<string, TableItem["status"]> = {
          AVAILABLE: "OCCUPIED",
          OCCUPIED: "CLEANING",
          CLEANING: "AVAILABLE",
          RESERVED: "OCCUPIED",
          OUT_OF_SERVICE: "AVAILABLE",
        };
        return { ...t, status: nextStatus[t.status] || "AVAILABLE" };
      })
    );
  };

  const filteredTables = tables.filter((t) => {
    if (filterSection !== "ALL" && t.section !== filterSection) return false;
    if (filterStatus !== "ALL" && t.status !== filterStatus) return false;
    return true;
  });

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Floor & Table Management</h1>
          <p className="text-sm text-slate-500">Live visual floor plan, occupancy status, and table assignments.</p>
        </div>
        <button className="inline-flex items-center space-x-2 rounded-lg bg-orange-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-orange-500 transition-colors">
          <Plus className="h-4 w-4" />
          <span>Add Dining Table</span>
        </button>
      </div>

      {/* Filters & Summary Bar */}
      <div className="flex flex-wrap items-center justify-between gap-4 rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
        <div className="flex flex-wrap items-center gap-3">
          <span className="text-xs font-semibold uppercase text-slate-400">Section:</span>
          {["ALL", "Main Dining", "Patio Garden", "VIP Lounge"].map((sec) => (
            <button
              key={sec}
              onClick={() => setFilterSection(sec)}
              className={`rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors ${
                filterSection === sec
                  ? "bg-slate-900 text-white"
                  : "bg-slate-100 text-slate-600 hover:bg-slate-200"
              }`}
            >
              {sec}
            </button>
          ))}
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <span className="text-xs font-semibold uppercase text-slate-400">Status:</span>
          {["ALL", "AVAILABLE", "OCCUPIED", "RESERVED", "CLEANING"].map((st) => (
            <button
              key={st}
              onClick={() => setFilterStatus(st)}
              className={`rounded-lg px-2.5 py-1 text-[11px] font-bold transition-colors ${
                filterStatus === st
                  ? "bg-orange-600 text-white"
                  : "bg-slate-100 text-slate-600 hover:bg-slate-200"
              }`}
            >
              {st}
            </button>
          ))}
        </div>
      </div>

      {/* Floor Plan Visual Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-5">
        {filteredTables.map((table) => (
          <div
            key={table.id}
            onClick={() => toggleStatus(table.id)}
            className={`cursor-pointer rounded-2xl border-2 p-5 shadow-sm transition-all duration-150 transform hover:-translate-y-0.5 ${
              statusColors[table.status]
            }`}
          >
            <div className="flex items-center justify-between">
              <span className="text-lg font-black tracking-tight text-slate-900">{table.number}</span>
              <span
                className={`rounded-full px-2 py-0.5 text-[10px] font-extrabold uppercase tracking-wider ${
                  statusBadges[table.status]
                }`}
              >
                {table.status}
              </span>
            </div>

            <p className="mt-1 text-xs text-slate-500 font-medium">{table.section}</p>

            <div className="mt-4 flex items-center justify-between pt-3 border-t border-slate-200/60 text-xs">
              <div className="flex items-center space-x-1.5 text-slate-600">
                <Users className="h-3.5 w-3.5" />
                <span>
                  {table.status === "OCCUPIED"
                    ? `${table.guestCount} / ${table.capacity} Guests`
                    : `Cap: ${table.capacity}`}
                </span>
              </div>

              {table.status === "OCCUPIED" && (
                <div className="flex items-center space-x-1 font-semibold text-amber-800">
                  <Clock className="h-3.5 w-3.5" />
                  <span>{table.timeSeated}</span>
                </div>
              )}
            </div>

            {table.currentServer && (
              <div className="mt-2 text-[11px] text-slate-500">
                Server: <span className="font-semibold text-slate-700">{table.currentServer}</span>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
