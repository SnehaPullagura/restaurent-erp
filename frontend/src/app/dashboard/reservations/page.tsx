"use client";

import React, { useState } from "react";
import {
  CalendarDays,
  Plus,
  Clock,
  Users,
  CheckCircle2,
  Phone,
  Grid,
  Search,
  X,
} from "lucide-react";

interface ReservationItem {
  id: string;
  guestName: string;
  phone: string;
  partySize: number;
  time: string;
  tableName: string;
  specialRequests?: string;
  status: "CONFIRMED" | "SEATED" | "CANCELLED" | "NO_SHOW";
}

const mockReservations: ReservationItem[] = [
  { id: "1", guestName: "Vikram Malhotra", phone: "+91 98450 67890", partySize: 4, time: "19:30 Today", tableName: "Table T-04", specialRequests: "Birthday celebration, bring dessert with candle", status: "CONFIRMED" },
  { id: "2", guestName: "Ananya Deshmukh", phone: "+91 98201 23456", partySize: 2, time: "20:00 Today", tableName: "Table T-08", specialRequests: "Quiet corner table requested", status: "CONFIRMED" },
  { id: "3", guestName: "Rohit & Friends", phone: "+91 99112 33445", partySize: 8, time: "20:30 Today", tableName: "VIP Lounge #1", specialRequests: "Pre-ordered starters", status: "CONFIRMED" },
  { id: "4", guestName: "Meera Nair", phone: "+91 97410 99887", partySize: 3, time: "13:00 Today", tableName: "Table T-02", status: "SEATED" },
];

export default function ReservationsPage() {
  const [reservations, setReservations] = useState<ReservationItem[]>(mockReservations);
  const [isModalOpen, setIsModalOpen] = useState(false);

  // Form state
  const [guestName, setGuestName] = useState("");
  const [phone, setPhone] = useState("");
  const [partySize, setPartySize] = useState(2);
  const [time, setTime] = useState("20:00 Today");
  const [tableName, setTableName] = useState("Table T-05");
  const [specialRequests, setSpecialRequests] = useState("");

  const handleCreateReservation = (e: React.FormEvent) => {
    e.preventDefault();
    const newRes: ReservationItem = {
      id: String(Date.now()),
      guestName,
      phone,
      partySize,
      time,
      tableName,
      specialRequests,
      status: "CONFIRMED",
    };
    setReservations([newRes, ...reservations]);
    setIsModalOpen(false);
  };

  const handleSeatGuest = (id: string) => {
    setReservations((prev) =>
      prev.map((r) => (r.id === id ? { ...r, status: "SEATED" as const } : r))
    );
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Table Reservations & Booking</h1>
          <p className="text-sm text-slate-500">Live booking diary, guest party sizes, table assignments, and seated status.</p>
        </div>
        <button
          onClick={() => setIsModalOpen(true)}
          className="inline-flex items-center space-x-2 rounded-lg bg-orange-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-orange-500 transition-colors"
        >
          <Plus className="h-4 w-4" />
          <span>New Table Booking</span>
        </button>
      </div>

      {/* Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Tonight's Total Bookings</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">{reservations.length} Parties</p>
          <span className="text-xs font-medium text-slate-500">17 Covers booked for dinner service</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Seated Guests</span>
          <p className="mt-2 text-2xl font-bold text-emerald-600">1 Party Seated</p>
          <span className="text-xs font-medium text-slate-500">3 Parties arriving between 19:30 - 20:30</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Peak Occupancy Slot</span>
          <p className="mt-2 text-2xl font-bold text-orange-600">20:00 - 21:30</p>
          <span className="text-xs font-medium text-slate-500">85% Tables committed</span>
        </div>
      </div>

      {/* Bookings List Table */}
      <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
        <table className="w-full text-left text-xs">
          <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
            <tr>
              <th className="px-6 py-3.5">Guest & Contact</th>
              <th className="px-6 py-3.5">Reservation Time</th>
              <th className="px-6 py-3.5">Party Size</th>
              <th className="px-6 py-3.5">Assigned Table</th>
              <th className="px-6 py-3.5">Special Requests</th>
              <th className="px-6 py-3.5">Status</th>
              <th className="px-6 py-3.5 text-right">Action</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {reservations.map((res) => (
              <tr key={res.id} className="hover:bg-slate-50/60 transition-colors">
                <td className="px-6 py-4 font-semibold text-slate-900">
                  <div className="font-bold">{res.guestName}</div>
                  <div className="text-[11px] text-slate-500">{res.phone}</div>
                </td>
                <td className="px-6 py-4 font-bold text-slate-800">{res.time}</td>
                <td className="px-6 py-4 text-slate-700 font-semibold">{res.partySize} Guests</td>
                <td className="px-6 py-4 font-mono font-bold text-orange-600">{res.tableName}</td>
                <td className="px-6 py-4 text-slate-500 font-medium">{res.specialRequests || "None"}</td>
                <td className="px-6 py-4">
                  {res.status === "CONFIRMED" ? (
                    <span className="inline-flex items-center rounded-full bg-blue-100 px-2.5 py-0.5 text-[11px] font-bold text-blue-800">
                      CONFIRMED
                    </span>
                  ) : (
                    <span className="inline-flex items-center rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-800">
                      SEATED
                    </span>
                  )}
                </td>
                <td className="px-6 py-4 text-right">
                  {res.status === "CONFIRMED" && (
                    <button
                      onClick={() => handleSeatGuest(res.id)}
                      className="rounded-lg bg-emerald-600 px-3 py-1.5 text-xs font-bold text-white shadow-xs hover:bg-emerald-500 transition-colors"
                    >
                      Seat Party
                    </button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* New Booking Modal */}
      {isModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/60 backdrop-blur-xs p-4">
          <form onSubmit={handleCreateReservation} className="w-full max-w-md rounded-2xl bg-white p-6 shadow-2xl space-y-4">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3">
              <h3 className="text-base font-bold text-slate-900">New Table Booking</h3>
              <button type="button" onClick={() => setIsModalOpen(false)} className="text-slate-400 hover:text-slate-600">
                <X className="h-5 w-5" />
              </button>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Guest Full Name</label>
              <input
                type="text"
                required
                value={guestName}
                onChange={(e) => setGuestName(e.target.value)}
                placeholder="e.g. Rahul Verma"
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="text-xs font-semibold text-slate-600">Contact Number</label>
                <input
                  type="tel"
                  required
                  value={phone}
                  onChange={(e) => setPhone(e.target.value)}
                  placeholder="+91 98765 00000"
                  className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
                />
              </div>
              <div>
                <label className="text-xs font-semibold text-slate-600">Party Size (Guests)</label>
                <input
                  type="number"
                  min="1"
                  max="20"
                  value={partySize}
                  onChange={(e) => setPartySize(Number(e.target.value))}
                  className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
                />
              </div>
            </div>

            <div className="grid grid-cols-2 gap-3">
              <div>
                <label className="text-xs font-semibold text-slate-600">Booking Time</label>
                <input
                  type="text"
                  value={time}
                  onChange={(e) => setTime(e.target.value)}
                  className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
                />
              </div>
              <div>
                <label className="text-xs font-semibold text-slate-600">Assigned Table</label>
                <input
                  type="text"
                  value={tableName}
                  onChange={(e) => setTableName(e.target.value)}
                  className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
                />
              </div>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Special Notes</label>
              <input
                type="text"
                value={specialRequests}
                onChange={(e) => setSpecialRequests(e.target.value)}
                placeholder="e.g. Window side, High chair required"
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <button
              type="submit"
              className="mt-4 w-full rounded-xl bg-orange-600 py-2.5 text-xs font-bold text-white shadow-md hover:bg-orange-500"
            >
              Confirm Reservation & Notify Guest &rarr;
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
