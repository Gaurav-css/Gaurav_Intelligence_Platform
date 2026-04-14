"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { clearCorpus } from "@/lib/api";

export function ClearCorpusButton() {
  const [isDeleting, setIsDeleting] = useState(false);
  const router = useRouter();

  const handleClear = async () => {
    if (!confirm("Are you sure you want to delete all books and chunks from the system?")) return;
    
    setIsDeleting(true);
    try {
      await clearCorpus();
      router.refresh();
    } catch (e) {
      alert("Failed to clear corpus");
    } finally {
      setIsDeleting(false);
    }
  };

  return (
    <button 
      onClick={handleClear}
      disabled={isDeleting}
      className="rounded-full bg-red-500/10 px-4 py-1.5 text-sm font-semibold text-red-600 hover:bg-red-500/20 disabled:opacity-50 transition-colors"
    >
      {isDeleting ? "Clearing..." : "Delete All Records"}
    </button>
  );
}
