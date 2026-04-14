import { BookCard } from "@/components/BookCard";
import { UploadForm } from "@/components/UploadForm";
import { getBooks } from "@/lib/api";
import { ClearCorpusButton } from "@/components/ClearCorpusButton";

export const dynamic = "force-dynamic";

export default async function HomePage() {
  const books = await getBooks();

  return (
    <section className="space-y-12">
      <div className="grid gap-6 rounded-[2rem] bg-white/60 p-8 shadow-[0_8px_32px_rgba(0,0,0,0.04)] backdrop-blur-md lg:grid-cols-[1.4fr_0.8fr] border border-ink/5">
        <div className="space-y-4">
          <p className="text-xs font-bold uppercase tracking-[0.3em] text-brass">
            Document Intelligence Platform
          </p>
          <h1 className="max-w-2xl text-4xl font-extrabold tracking-tight text-ink sm:text-5xl lg:leading-[1.1]">
            Automated Book Ingestion & AI Synthesis Studio
          </h1>
          <p className="max-w-2xl text-base font-medium leading-relaxed text-ink/60">
            Enterprise-ready orchestrator for automated web scraping, 
            semantic chunk embedding, structured AI insight extraction, 
            and retrieval-augmented generation.
          </p>
        </div>
        <div className="flex flex-col justify-end rounded-3xl bg-ink p-8 text-white shadow-inner">
          <UploadForm />
        </div>
      </div>

      <div className="space-y-6 border-t border-ink/10 pt-10">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-4">
            <h2 className="text-2xl font-bold tracking-tight text-ink">Corpus Index</h2>
            <span className="rounded-full bg-ink/5 px-3 py-1 text-sm font-semibold text-ink/60">
              {books.length} records
            </span>
          </div>
          {books.length > 0 && <ClearCorpusButton />}
        </div>
        
        {books.length > 0 ? (
          <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
            {books.map((book) => (
              <BookCard key={book.id} book={book} />
            ))}
          </div>
        ) : (
          <div className="flex min-h-[30vh] flex-col items-center justify-center rounded-2xl border border-dashed border-ink/20 bg-ink/5 text-ink/50">
            <p className="font-medium">No documents ingested yet.</p>
            <p className="mt-1 text-sm">Use the panel above to ingest a target URL.</p>
          </div>
        )}
      </div>
    </section>
  );
}
