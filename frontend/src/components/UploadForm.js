"use client";

import { useState } from "react";
import { uploadBook } from "@/lib/api";

export function UploadForm() {
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    if (!url) return;

    setLoading(true);
    setError(null);
    setSuccess(false);

    try {
      await uploadBook({ source_url: url });
      setSuccess(true);
      setUrl("");
      // Force page refresh to show the new book in the server-rendered list
      window.location.reload();
    } catch (err) {
      setError("Failed to ingest book. Ensure the URL is valid and the backend is running.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} className="flex w-full max-w-xl flex-col gap-3 rounded-2xl bg-white/10 p-5 backdrop-blur-md">
      <h3 className="text-sm font-semibold tracking-widest text-white/80 uppercase">Ingest Remote Book</h3>
      <div className="flex gap-2">
        <input
          type="url"
          required
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          placeholder="https://example.com/book-page"
          className="flex-1 rounded-xl border border-white/20 bg-ink/50 px-4 py-2.5 text-sm text-white placeholder-white/40 shadow-inner outline-none transition focus:border-brass/60 focus:bg-ink/70"
        />
        <button
          type="submit"
          disabled={loading}
          className="rounded-xl border border-white/10 bg-white/10 px-6 py-2.5 text-sm font-semibold text-white shadow-sm transition hover:bg-white/20 active:scale-95 disabled:opacity-50"
        >
          {loading ? "Processing..." : "Ingest"}
        </button>
      </div>
      {error && <p className="text-xs text-rust font-medium">{error}</p>}
      {success && <p className="text-xs text-green-400 font-medium">Book inserted into pipeline!</p>}
    </form>
  );
}
