"use client";

import React, { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { Building, LogOut, User, Bell, ChevronDown } from "lucide-react";
import { useAuthStore } from "../../stores/auth-store";
import { apiClient } from "../../lib/api-client";
import { Branch } from "../../types/org";

export default function Header() {
  const router = useRouter();
  const { user, activeBranchId, setActiveBranchId, logout } = useAuthStore();
  const [branches, setBranches] = useState<Branch[]>([]);

  useEffect(() => {
    if (user?.organization_id) {
      apiClient
        .get(`/organizations/${user.organization_id}/branches`)
        .then((res) => {
          setBranches(res.data);
          if (!activeBranchId && res.data.length > 0) {
            setActiveBranchId(res.data[0].id);
          }
        })
        .catch(() => {});
    }
  }, [user, activeBranchId, setActiveBranchId]);

  const handleLogout = () => {
    logout();
    router.push("/login");
  };

  return (
    <header className="flex h-16 shrink-0 items-center justify-between border-b border-slate-200 bg-white px-6 shadow-sm">
      {/* Branch Selector */}
      <div className="flex items-center space-x-3">
        <div className="flex items-center space-x-2 rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-sm">
          <Building className="h-4 w-4 text-orange-600" />
          <span className="text-xs font-semibold uppercase text-slate-500">Outlet:</span>
          <select
            value={activeBranchId || ""}
            onChange={(e) => setActiveBranchId(e.target.value)}
            className="bg-transparent font-semibold text-slate-800 focus:outline-none cursor-pointer"
          >
            {branches.map((b) => (
              <option key={b.id} value={b.id}>
                {b.name} ({b.code})
              </option>
            ))}
            {branches.length === 0 && (
              <option value="">Downtown Flagship Outlet</option>
            )}
          </select>
        </div>
      </div>

      {/* User Actions & Notifications */}
      <div className="flex items-center space-x-4">
        <button className="relative rounded-lg p-2 text-slate-400 hover:bg-slate-100 hover:text-slate-600">
          <Bell className="h-5 w-5" />
          <span className="absolute top-1.5 right-1.5 h-2 w-2 rounded-full bg-orange-500"></span>
        </button>

        <div className="h-6 w-px bg-slate-200" />

        {/* User Pill */}
        <div className="flex items-center space-x-3">
          <div className="flex h-8 w-8 items-center justify-center rounded-full bg-slate-900 text-xs font-bold text-white">
            {user?.first_name?.[0] || "A"}
          </div>
          <div className="hidden sm:block text-left">
            <p className="text-xs font-semibold text-slate-800">
              {user ? `${user.first_name} ${user.last_name}` : "Administrator"}
            </p>
            <p className="text-[10px] text-slate-500 font-medium">
              {user?.is_superadmin ? "Superadmin" : user?.roles?.[0]?.name || "Staff"}
            </p>
          </div>

          <button
            onClick={handleLogout}
            title="Sign Out"
            className="ml-2 rounded-lg p-1.5 text-slate-400 hover:bg-rose-50 hover:text-rose-600 transition-colors"
          >
            <LogOut className="h-4 w-4" />
          </button>
        </div>
      </div>
    </header>
  );
}
