"use client";

import React, { useState } from "react";
import {
  Users,
  Plus,
  Search,
  Clock,
  CircleDollarSign,
  CalendarCheck,
  CheckCircle2,
  FileSpreadsheet,
  Building,
  X,
  Play,
} from "lucide-react";

interface EmployeeRow {
  id: string;
  code: string;
  name: string;
  designation: string;
  department: string;
  salary: number;
  phone: string;
  todayStatus: "PRESENT" | "CLOCK_IN" | "ABSENT";
  workedHours: number;
}

const mockEmployees: EmployeeRow[] = [
  { id: "1", code: "EMP-101", name: "Sanjay Singhania", designation: "Executive Head Chef", department: "Kitchen & Production", salary: 75000.0, phone: "+91 98111 22334", todayStatus: "PRESENT", workedHours: 7.5 },
  { id: "2", code: "EMP-102", name: "Ramesh Thapa", designation: "Sous Chef / Tandoor Master", department: "Kitchen & Production", salary: 45000.0, phone: "+91 98222 33445", todayStatus: "PRESENT", workedHours: 8.0 },
  { id: "3", code: "EMP-103", name: "Alex Rozario", designation: "Senior Captain / Floor Host", department: "Service & Floor", salary: 32000.0, phone: "+91 98333 44556", todayStatus: "PRESENT", workedHours: 6.8 },
  { id: "4", code: "EMP-104", name: "Sarah Mathews", designation: "Cashier & POS Operator", department: "Front Office", salary: 28000.0, phone: "+91 98444 55667", todayStatus: "PRESENT", workedHours: 7.2 },
  { id: "5", code: "EMP-105", name: "Deepak Kumar", designation: "Inventory & Storekeeper", department: "Stores & Logistics", salary: 26000.0, phone: "+91 98555 66778", todayStatus: "PRESENT", workedHours: 8.2 },
];

export default function WorkforcePage() {
  const [employees, setEmployees] = useState<EmployeeRow[]>(mockEmployees);
  const [isPayrollModalOpen, setIsPayrollModalOpen] = useState(false);
  const [isPayrollRunDone, setIsPayrollRunDone] = useState(false);

  const totalMonthlyGross = employees.reduce((s, e) => s + e.salary, 0);

  const handleRunPayroll = () => {
    setIsPayrollRunDone(true);
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-slate-900 tracking-tight">Workforce, Shifts & Jurisdictional Payroll</h1>
          <p className="text-sm text-slate-500">Employee directory, attendance time tracking, overtime, and monthly payroll engine.</p>
        </div>
        <div className="flex items-center space-x-3">
          <button
            onClick={() => setIsPayrollModalOpen(true)}
            className="inline-flex items-center space-x-2 rounded-lg bg-orange-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-orange-500 transition-colors"
          >
            <CircleDollarSign className="h-4 w-4" />
            <span>Run Monthly Payroll</span>
          </button>
        </div>
      </div>

      {/* Overview Metric Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Total Headcount</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">{employees.length} Staff Members</p>
          <span className="text-xs font-medium text-slate-500">100% Clocked-in today</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Monthly Payroll Obligation</span>
          <p className="mt-2 text-2xl font-bold text-slate-900">₹{totalMonthlyGross.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</p>
          <span className="text-xs font-medium text-slate-500">Base salary + allowances</span>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <span className="text-xs font-semibold uppercase text-slate-400">Labor Cost % Ratio</span>
          <p className="mt-2 text-2xl font-bold text-indigo-600">18.4%</p>
          <span className="text-xs font-medium text-slate-500">Within industry benchmark (&lt; 22%)</span>
        </div>
      </div>

      {/* Staff Directory Table */}
      <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
        <div className="p-4 border-b border-slate-100 flex items-center justify-between">
          <h3 className="text-sm font-bold text-slate-900">Branch Staff Directory & Attendance</h3>
          <span className="text-xs text-slate-500">Live roster</span>
        </div>

        <table className="w-full text-left text-xs">
          <thead className="border-b border-slate-200 bg-slate-50/80 font-bold uppercase tracking-wider text-slate-500">
            <tr>
              <th className="px-6 py-3.5">Employee Name & Code</th>
              <th className="px-6 py-3.5">Designation</th>
              <th className="px-6 py-3.5">Department</th>
              <th className="px-6 py-3.5">Monthly Base Salary</th>
              <th className="px-6 py-3.5">Today's Clock-in</th>
              <th className="px-6 py-3.5">Worked Hours</th>
              <th className="px-6 py-3.5">Status</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {employees.map((emp) => (
              <tr key={emp.id} className="hover:bg-slate-50/60 transition-colors">
                <td className="px-6 py-4 font-semibold text-slate-900">
                  <div className="font-bold">{emp.name}</div>
                  <span className="text-[10px] font-mono text-slate-400">{emp.code} · {emp.phone}</span>
                </td>
                <td className="px-6 py-4 text-slate-800 font-semibold">{emp.designation}</td>
                <td className="px-6 py-4 text-slate-600">{emp.department}</td>
                <td className="px-6 py-4 font-black text-slate-900">₹{emp.salary.toLocaleString("en-IN", { minimumFractionDigits: 2 })}</td>
                <td className="px-6 py-4 font-bold text-emerald-700">09:15 AM</td>
                <td className="px-6 py-4 font-medium text-slate-700">{emp.workedHours} hrs</td>
                <td className="px-6 py-4">
                  <span className="inline-flex items-center rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-800">
                    ON DUTY
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Payroll Run Modal */}
      {isPayrollModalOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/60 backdrop-blur-xs p-4">
          <div className="w-full max-w-lg rounded-2xl bg-white p-6 shadow-2xl space-y-5">
            <div className="flex items-center justify-between border-b border-slate-100 pb-3">
              <div className="flex items-center space-x-2">
                <CircleDollarSign className="h-5 w-5 text-orange-600" />
                <h3 className="text-base font-bold text-slate-900">Execute Monthly Payroll Run (August 2026)</h3>
              </div>
              <button onClick={() => { setIsPayrollModalOpen(false); setIsPayrollRunDone(false); }} className="text-slate-400 hover:text-slate-600">
                <X className="h-5 w-5" />
              </button>
            </div>

            {!isPayrollRunDone ? (
              <div className="space-y-4 text-xs">
                <p className="text-slate-600 leading-relaxed">
                  The automated payroll engine will compute base wages, overtime premiums (1.5x hourly rate), standard allowances, and calculate 12% statutory provident fund deductions across all <strong>{employees.length}</strong> active branch employees.
                </p>

                <div className="rounded-xl bg-slate-50 p-4 border border-slate-200 space-y-2">
                  <div className="flex justify-between font-medium text-slate-600">
                    <span>Total Gross Wages:</span>
                    <span className="font-bold text-slate-900">₹{(totalMonthlyGross + employees.length * 2000).toFixed(2)}</span>
                  </div>
                  <div className="flex justify-between font-medium text-slate-600">
                    <span>Statutory 12% Deductions:</span>
                    <span className="font-bold text-rose-600">- ₹{(totalMonthlyGross * 0.12).toFixed(2)}</span>
                  </div>
                  <div className="pt-2 border-t border-slate-200 flex justify-between text-sm font-black text-slate-900">
                    <span>Net Disbursable Amount:</span>
                    <span className="text-emerald-600">₹{(totalMonthlyGross * 0.88 + employees.length * 2000).toFixed(2)}</span>
                  </div>
                </div>

                <button
                  onClick={handleRunPayroll}
                  className="flex w-full items-center justify-center space-x-2 rounded-xl bg-orange-600 py-3 text-xs font-bold text-white shadow-md hover:bg-orange-500 transition-colors"
                >
                  <Play className="h-4 w-4 fill-current" />
                  <span>Execute & Generate Payslips</span>
                </button>
              </div>
            ) : (
              <div className="py-4 text-center space-y-3">
                <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-emerald-100 text-emerald-600">
                  <CheckCircle2 className="h-7 w-7" />
                </div>
                <h4 className="text-base font-bold text-slate-900">Payroll Run Successfully Generated!</h4>
                <p className="text-xs text-slate-500">
                  <strong>{employees.length} Payslips</strong> generated and queued for direct bank disbursement.
                </p>
                <button
                  onClick={() => { setIsPayrollModalOpen(false); setIsPayrollRunDone(false); }}
                  className="mt-3 rounded-xl bg-slate-900 px-6 py-2.5 text-xs font-bold text-white hover:bg-slate-800"
                >
                  Close
                </button>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
