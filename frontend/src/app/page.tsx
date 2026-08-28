"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { useAuthStore } from "../stores/auth-store";

export default function Home() {
  const router = useRouter();
  const { isAuthenticated, fetchProfile, isLoading } = useAuthStore();

  useEffect(() => {
    fetchProfile().then(() => {
      if (localStorage.getItem("access_token")) {
        router.push("/dashboard");
      } else {
        router.push("/login");
      }
    });
  }, [fetchProfile, router]);

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-900 text-white">
      <div className="flex flex-col items-center space-y-4">
        <div className="h-12 w-12 animate-spin rounded-full border-4 border-orange-500 border-t-transparent"></div>
        <p className="text-sm font-medium tracking-wide text-slate-300">Initializing RestaurantOS ERP...</p>
      </div>
    </div>
  );
}
