"use client";

import React, { useState } from "react";
import { X, Save, AlertCircle, Layers } from "lucide-react";

interface TableReservationEngineModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSuccess: (data: any) => void;
}

export function TableReservationEngineFormModal({ isOpen, onClose, onSuccess }: TableReservationEngineModalProps) {
  const [formData, setFormData] = useState({
    name: "",
    code: "",
    category: "CORE_OPS",
    base_value: 0,
    rate_factor: 1.0,
    variance_threshold: 5.0,
    description: "",
  });

  const [error, setError] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (!isOpen) return null;

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!formData.name || !formData.code) {
      setError("Name and Code are strictly required fields.");
      return;
    }
    setError(null);
    setIsSubmitting(true);
    setTimeout(() => {
      onSuccess(formData);
      setIsSubmitting(false);
      onClose();
    }, 400);
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 backdrop-blur-sm p-4">
      <div className="bg-slate-900 border border-slate-800 rounded-2xl max-w-lg w-full p-6 shadow-2xl space-y-5 animate-in fade-in zoom-in-95 duration-150">
        <div className="flex items-center justify-between border-b border-slate-800 pb-4">
          <div className="flex items-center gap-2">
            <Layers className="w-5 h-5 text-orange-500" />
            <h3 className="text-lg font-bold text-slate-100">Create Table Reservation & Guest Seating</h3>
          </div>
          <button onClick={onClose} className="text-slate-400 hover:text-slate-200">
            <X className="w-5 h-5" />
          </button>
        </div>

        {error && (
          <div className="p-3 bg-rose-500/10 border border-rose-500/20 text-rose-400 text-xs rounded-lg flex items-center gap-2">
            <AlertCircle className="w-4 h-4 flex-shrink-0" />
            <span>{error}</span>
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="text-xs font-semibold text-slate-300">Name</label>
              <input
                type="text"
                placeholder="e.g. Standard Protocol"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500"
              />
            </div>
            <div>
              <label className="text-xs font-semibold text-slate-300">Code</label>
              <input
                type="text"
                placeholder="e.g. TABLE_-01"
                value={formData.code}
                onChange={(e) => setFormData({ ...formData, code: e.target.value.toUpperCase() })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500 font-mono"
              />
            </div>
          </div>

          <div className="grid grid-cols-3 gap-3">
            <div>
              <label className="text-xs font-semibold text-slate-300">Base Value (₹)</label>
              <input
                type="number"
                value={formData.base_value}
                onChange={(e) => setFormData({ ...formData, base_value: parseFloat(e.target.value) || 0 })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500 font-mono"
              />
            </div>
            <div>
              <label className="text-xs font-semibold text-slate-300">Rate Factor</label>
              <input
                type="number"
                step="0.05"
                value={formData.rate_factor}
                onChange={(e) => setFormData({ ...formData, rate_factor: parseFloat(e.target.value) || 1 })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500 font-mono"
              />
            </div>
            <div>
              <label className="text-xs font-semibold text-slate-300">Tolerance (%)</label>
              <input
                type="number"
                value={formData.variance_threshold}
                onChange={(e) => setFormData({ ...formData, variance_threshold: parseFloat(e.target.value) || 0 })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500 font-mono"
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-300">Description</label>
            <textarea
              rows={2}
              placeholder="Operational description or procedural notes..."
              value={formData.description}
              onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500"
            />
          </div>

          <div className="flex justify-end gap-3 pt-3 border-t border-slate-800">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-sm font-medium rounded-lg transition"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={isSubmitting}
              className="flex items-center gap-2 px-5 py-2 bg-orange-600 hover:bg-orange-700 text-white text-sm font-medium rounded-lg transition shadow-md"
            >
              <Save className="w-4 h-4" />
              Save Entity
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
