import "./globals.css";
import Link from "next/link";

export const metadata = {
  title: "Document Intelligence Platform",
  description: "Book ingestion, AI insights, and RAG question answering."
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body className="min-h-screen">
        <header className="border-b border-ink/10 bg-white/60 backdrop-blur">
          <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-4">
            <Link href="/" className="text-xl font-semibold tracking-tight text-rust">
              Document Intelligence
            </Link>
            <nav className="flex items-center gap-6 text-sm font-medium text-ink/70">
              <Link href="/">Books</Link>
              <Link href="/qa">Q&A</Link>
            </nav>
          </div>
        </header>
        <main className="mx-auto max-w-6xl px-6 py-10">{children}</main>
      </body>
    </html>
  );
}
