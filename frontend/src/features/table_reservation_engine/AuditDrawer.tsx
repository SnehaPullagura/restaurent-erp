"use client";

import React from "react";
import { X, ShieldCheck, Clock, FileJson, ArrowRight, User } from "lucide-react";

interface AuditLogEntry {
  id: string;
  eventName: string;
  performedBy: string;
  timestamp: string;
  checksum: string;
  details: Record<string, any>;
}

interface TableReservationEngineAuditDrawerProps {
  isOpen: boolean;
  onClose: () => void;
  entityName: string;
  entityCode: string;
}

export function TableReservationEngineAuditDrawer({
  isOpen,
  onClose,
  entityName,
  entityCode,
}: TableReservationEngineAuditDrawerProps) {
  if (!isOpen) return null;

  const mockLogs: AuditLogEntry[] = [
    {
      id: "log-01",
      eventName: "TABLE__INITIALIZED",
      performedBy: "admin@restaurantos.io",
      timestamp: new Date().toISOString(),
      checksum: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      details: { status: "ACTIVE", version: 1, baseValue: 12500 },
    },
    {
      id: "log-02",
      eventName: "TABLE__UPDATED",
      performedBy: "admin@restaurantos.io",
      timestamp: new Date(Date.now() - 3600000).toISOString(),
      checksum: "ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb",
      details: { rateFactor: 1.05, tolerance: 3.5 },
    },
  ];

  return (
    <div className="fixed inset-0 z-50 overflow-hidden bg-black/60 backdrop-blur-xs">
      <div className="absolute inset-y-0 right-0 max-w-full flex pl-10">
        <div className="w-screen max-w-md bg-slate-900 border-l border-slate-800 p-6 space-y-6 shadow-2xl animate-in slide-in-from-right duration-200">
          <div className="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 className="text-lg font-bold text-slate-100 flex items-center gap-2">
                <ShieldCheck className="w-5 h-5 text-emerald-400" />
                Audit Trail
              </h3>
              <p className="text-xs text-slate-400 font-mono mt-0.5">{entityCode} — {entityName}</p>
            </div>
            <button onClick={onClose} className="text-slate-400 hover:text-slate-200">
              <X className="w-5 h-5" />
            </button>
          </div>

          <div className="space-y-4 overflow-y-auto max-h-[calc(100vh-140px)] pr-2">
            {mockLogs.map((log) => (
              <div key={log.id} className="p-4 bg-slate-950 border border-slate-800/80 rounded-xl space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-semibold text-orange-400">{log.eventName}</span>
                  <span className="text-[11px] text-slate-500 flex items-center gap-1">
                    <Clock className="w-3 h-3" />
                    {new Date(log.timestamp).toLocaleTimeString()}
                  </span>
                </div>

                <div className="text-xs text-slate-300 flex items-center gap-1.5">
                  <User className="w-3.5 h-3.5 text-slate-400" />
                  <span>{log.performedBy}</span>
                </div>

                <div className="bg-slate-900 p-2.5 rounded-lg border border-slate-800 text-[11px] font-mono text-slate-400 space-y-1">
                  <div className="flex items-center justify-between text-slate-500">
                    <span>Integrity SHA-256</span>
                    <FileJson className="w-3 h-3" />
                  </div>
                  <div className="truncate text-slate-300">{log.checksum}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
