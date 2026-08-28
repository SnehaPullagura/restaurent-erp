"use client";

import React, { useState } from "react";
import {
  Truck,
  Plus,
  Search,
  CheckCircle2,
  Clock,
  Building,
  FileText,
  DollarSign,
  PackageCheck,
  Star,
  X,
  ArrowRight,
} from "lucide-react";

interface SupplierItem {
  id: string;
  name: string;
  code: string;
  contactPerson: string;
  phone: string;
  category: string;
  rating: number;
  paymentTerms: string;
}

interface PurchaseOrderRow {
  id: string;
  poNumber: string;
  supplierName: string;
  itemsSummary: string;
  orderDate: string;
  expectedDate: string;
  totalAmount: number;
  status: "ISSUED" | "PARTIALLY_RECEIVED" | "COMPLETED";
}

const mockSuppliers: SupplierItem[] = [
  { id: "1", name: "FarmFresh Poultry & Meats LLP", code: "SUP-01", contactPerson: "Rajesh Sharma", phone: "+91 98450 11223", category: "Poultry & Meat", rating: 4.8, paymentTerms: "30 Days Net" },
  { id: "2", name: "Gokul Dairy & Co-Operative", code: "SUP-02", contactPerson: "Suresh Patel", phone: "+91 98220 44556", category: "Dairy & Butter", rating: 4.9, paymentTerms: "15 Days Net" },
  { id: "3", name: "Royal Grain Agro Importers", code: "SUP-03", contactPerson: "Amitabh Sen", phone: "+91 99001 77889", category: "Dry Pantry & Rice", rating: 4.6, paymentTerms: "45 Days Net" },
];

const mockPOs: PurchaseOrderRow[] = [
  { id: "1", poNumber: "PO-202608-1092", supplierName: "FarmFresh Poultry & Meats", itemsSummary: "100 KG Boneless Chicken", orderDate: "27 Aug 2026", expectedDate: "28 Aug 2026", totalAmount: 29400.0, status: "ISSUED" },
  { id: "2", poNumber: "PO-202608-1090", supplierName: "Gokul Dairy & Co-Operative", itemsSummary: "40 KG Dairy Butter, 30 KG Paneer", orderDate: "26 Aug 2026", expectedDate: "27 Aug 2026", totalAmount: 28800.0, status: "COMPLETED" },
  { id: "3", poNumber: "PO-202608-1088", supplierName: "Royal Grain Agro Importers", itemsSummary: "300 KG Aged Basmati Rice", orderDate: "24 Aug 2026", expectedDate: "26 Aug 2026", totalAmount: 34650.0, status: "COMPLETED" },
];

export default function ProcurementPage() {
  const [activeTab, setActiveTab] = useState<"ORDERS" | "SUPPLIERS">("ORDERS");
  const [orders, setOrders] = useState<PurchaseOrderRow[]>(mockPOs);
  const [suppliers, setSuppliers] = useState<SupplierItem[]>(mockSuppliers);
  const [isPoModalOpen, setIsPoModalOpen] = useState(false);

  // New PO Form state
  const [selectedSupplier, setSelectedSupplier] = useState(mockSuppliers[0].id);
  const [itemDescription, setItemDescription] = useState("100 KG Boneless Chicken Breast");
  const [poAmount, setPoAmount] = useState(28000.0);

  const handleCreatePo = (e: React.FormEvent) => {
    e.preventDefault();
    const sup = suppliers.find((s) => s.id === selectedSupplier);
    if (!sup) return;

    const newPo: PurchaseOrderRow = {
      id: String(Date.now()),
      poNumber: `PO-202608-${Math.floor(1000 + Math.random() * 9000)}`,
      supplierName: sup.name,
      itemsSummary: itemDescription,
      orderDate: "Today",
      expectedDate: "Tomorrow",
      totalAmount: Math.round(poAmount * 1.05), // with 5% tax
      status: "ISSUED",
    };

    setOrders([newPo, ...orders]);
    setIsPoModalOpen(false);
  };

  const handleReceiveGRN = (poId: string) => {
    setOrders((prev) =>
      prev.map((po) => (po.id === poId ? { ...po, status: "COMPLETED" as const } : po))
    );
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Procurement & Supplier Management</h1>
          <p className="text-sm text-slate-500">Purchase orders, supplier contracts, receiving inspection (GRN), and price tracking.</p>
        </div>
        <button
          onClick={() => setIsPoModalOpen(true)}
          className="inline-flex items-center space-x-2 rounded-lg bg-orange-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-orange-500 transition-colors"
        >
          <Plus className="h-4 w-4" />
          <span>Generate Purchase Order (PO)</span>
        </button>
      </div>

      {/* Overview Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Active Purchase Orders</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">{orders.filter((o) => o.status === "ISSUED").length} Open POs</p>
          <span className="text-xs font-medium text-slate-500">Awaiting vendor delivery</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Total Month Procurement</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">₹92,850.00</p>
          <span className="text-xs font-medium text-slate-500">Across 3 Approved Suppliers</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Supplier Quality Score</span>
          <p className="mt-2 text-2xl font-bold text-emerald-600">4.76 / 5.0</p>
          <span className="text-xs font-medium text-slate-500">98.2% On-Time Delivery</span>
        </div>
      </div>

      {/* Tabs */}
      <div className="flex rounded-xl bg-slate-100 p-1 w-fit">
        <button
          onClick={() => setActiveTab("ORDERS")}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeTab === "ORDERS" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
          }`}
        >
          Purchase Orders (POs)
        </button>
        <button
          onClick={() => setActiveTab("SUPPLIERS")}
          className={`rounded-lg px-4 py-2 text-xs font-bold transition-all ${
            activeTab === "SUPPLIERS" ? "bg-white text-slate-900 shadow-sm" : "text-slate-500 hover:text-slate-900"
          }`}
        >
          Approved Suppliers Directory
        </button>
      </div>

      {/* Tab 1: POs Table */}
      {activeTab === "ORDERS" && (
        <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
              <tr>
                <th className="px-6 py-3.5">PO Number</th>
                <th className="px-6 py-3.5">Supplier Name</th>
                <th className="px-6 py-3.5">Items Summary</th>
                <th className="px-6 py-3.5">Expected Delivery</th>
                <th className="px-6 py-3.5">Total Amount (Inc. GST)</th>
                <th className="px-6 py-3.5">Status</th>
                <th className="px-6 py-3.5 text-right">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100">
              {orders.map((po) => (
                <tr key={po.id} className="hover:bg-slate-50/60 transition-colors">
                  <td className="px-6 py-4 font-mono font-bold text-slate-900">{po.poNumber}</td>
                  <td className="px-6 py-4 font-semibold text-slate-800">{po.supplierName}</td>
                  <td className="px-6 py-4 text-slate-600">{po.itemsSummary}</td>
                  <td className="px-6 py-4 text-slate-500">{po.expectedDate}</td>
                  <td className="px-6 py-4 font-black text-slate-900">₹{po.totalAmount.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</td>
                  <td className="px-6 py-4">
                    {po.status === "ISSUED" ? (
                      <span className="inline-flex items-center space-x-1 rounded-full bg-blue-100 px-2.5 py-0.5 text-[11px] font-bold text-blue-800">
                        <Clock className="h-3 w-3" />
                        <span>ISSUED</span>
                      </span>
                    ) : (
                      <span className="inline-flex items-center space-x-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-800">
                        <CheckCircle2 className="h-3 w-3" />
                        <span>RECEIVED & STOCKED</span>
                      </span>
                    )}
                  </td>
                  <td className="px-6 py-4 text-right">
                    {po.status === "ISSUED" ? (
                      <button
                        onClick={() => handleReceiveGRN(po.id)}
                        className="rounded-lg bg-orange-600 px-3 py-1.5 text-xs font-bold text-white shadow-xs hover:bg-orange-500 transition-colors"
                      >
                        Receive GRN
                      </button>
                    ) : (
                      <span className="text-[11px] font-semibold text-slate-400">Completed</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* Tab 2: Suppliers Directory */}
      {activeTab === "SUPPLIERS" && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
          {suppliers.map((sup) => (
            <div key={sup.id} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm space-y-3">
              <div className="flex items-start justify-between">
                <div>
                  <span className="text-[10px] font-bold text-slate-400 font-mono">{sup.code}</span>
                  <h3 className="text-sm font-bold text-slate-900">{sup.name}</h3>
                  <span className="text-xs text-orange-600 font-semibold">{sup.category}</span>
                </div>
                <div className="flex items-center space-x-1 rounded bg-amber-50 px-2 py-0.5 text-xs font-bold text-amber-700 border border-amber-200">
                  <Star className="h-3 w-3 fill-current" />
                  <span>{sup.rating}</span>
                </div>
              </div>

              <div className="pt-2 border-t border-slate-100 text-xs space-y-1 text-slate-600">
                <p>Contact: <strong>{sup.contactPerson}</strong></p>
                <p>Phone: <strong>{sup.phone}</strong></p>
                <p>Terms: <strong>{sup.paymentTerms}</strong></p>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Generate PO Modal */}
      {isPoModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/60 backdrop-blur-xs p-4">
          <form onSubmit={handleCreatePo} className="w-full max-w-md rounded-2xl bg-white p-6 shadow-2xl space-y-4">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3">
              <h3 className="text-base font-bold text-slate-900">Generate Purchase Order</h3>
              <button type="button" onClick={() => setIsPoModalOpen(false)} className="text-slate-400 hover:text-slate-600">
                <X className="h-5 w-5" />
              </button>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Select Supplier</label>
              <select
                value={selectedSupplier}
                onChange={(e) => setSelectedSupplier(e.target.value)}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              >
                {suppliers.map((s) => (
                  <option key={s.id} value={s.id}>
                    {s.name} ({s.category})
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Ordered Items Summary</label>
              <input
                type="text"
                value={itemDescription}
                onChange={(e) => setItemDescription(e.target.value)}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <div>
              <label className="text-xs font-semibold text-slate-600">Estimated Total Subtotal (₹)</label>
              <input
                type="number"
                value={poAmount}
                onChange={(e) => setPoAmount(Number(e.target.value))}
                className="mt-1 w-full rounded-lg border border-slate-300 p-2 text-xs font-semibold text-slate-900"
              />
            </div>

            <button
              type="submit"
              className="mt-4 w-full rounded-xl bg-orange-600 py-2.5 text-xs font-bold text-white shadow-md hover:bg-orange-500"
            >
              Issue Purchase Order &rarr;
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
