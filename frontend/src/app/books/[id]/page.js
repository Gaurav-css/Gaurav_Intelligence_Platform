import Link from "next/link";
import { getBookById, getRelatedBooks } from "@/lib/api";
import { BookCard } from "@/components/BookCard";

export const dynamic = "force-dynamic";

export default async function BookDetailPage({ params }) {
  const { id } = await params;
  const book = await getBookById(id);
  const { recommendations } = await getRelatedBooks(id);

  if (!book) {
    return (
      <div className="flex min-h-[50vh] items-center justify-center">
        <p className="text-lg font-medium text-ink/60">Book not found.</p>
      </div>
    );
  }

  return (
    <div className="space-y-12">
      <Link href="/" className="inline-flex items-center text-sm font-semibold text-ink/60 transition-colors hover:text-ink">
        &larr; Back to Dashboard
      </Link>

      <section className="grid gap-12 lg:grid-cols-[1fr_380px]">
        {/* Main Content Area */}
        <div className="space-y-8">
          <header className="space-y-4 border-b border-ink/10 pb-8">
            <div className="flex items-center gap-3 text-sm font-medium">
              <span className="rounded-full bg-brass/10 px-3 py-1 uppercase tracking-widest text-brass">
                {book.genre || "Uncategorized"}
              </span>
              <span className="text-ink/40">•</span>
              <span className="text-ink/60">{book.author || "Unknown Author"}</span>
            </div>
            <h1 className="text-4xl font-extrabold tracking-tight text-ink sm:text-5xl">
              {book.title}
            </h1>
          </header>

          <div className="space-y-6 text-ink/80">
            <h3 className="text-xl font-bold text-ink">AI Summary</h3>
            <p className="leading-loose text-lg">{book.summary || "No AI summary available yet."}</p>

            <h3 className="mt-10 text-xl font-bold text-ink">Original Description</h3>
            <p className="whitespace-pre-line leading-relaxed text-ink/70">
              {book.description || "No description provided."}
            </p>
          </div>
        </div>

        {/* Sidebar / Metadata Panel */}
        <aside className="space-y-6">
          <div className="rounded-2xl border border-ink/5 bg-white/60 p-6 shadow-sm backdrop-blur-md">
            <h3 className="text-sm font-semibold uppercase tracking-wider text-ink/50">
              Metadata & Insights
            </h3>
            
            <dl className="mt-6 flex flex-col gap-5">
              <div>
                <dt className="text-sm font-medium text-ink/60">Rating & Reviews</dt>
                <dd className="mt-1 flex items-baseline gap-2">
                  <span className="text-2xl font-bold text-rust">{book.rating || "—"}</span>
                  <span className="text-sm text-ink/50">({book.reviews_count || 0} reviews)</span>
                </dd>
              </div>

              <div className="h-px bg-ink/5" />

              <div>
                <dt className="text-sm font-medium text-ink/60">Sentimental Tone</dt>
                <dd className="mt-1 font-medium text-ink">{book.sentiment || "Neutral"}</dd>
              </div>

              <div className="h-px bg-ink/5" />

              <div>
                <dt className="text-sm font-medium text-ink/60">Recommendation Logic</dt>
                <dd className="mt-1 text-sm leading-relaxed text-ink/80">
                  {book.recommendation_note || "N/A"}
                </dd>
              </div>
            </dl>

            {book.book_url && (
              <a
                href={book.book_url}
                target="_blank"
                rel="noreferrer"
                className="mt-8 flex w-full items-center justify-center rounded-xl bg-ink py-3 text-sm font-semibold text-white transition-colors hover:bg-pine"
              >
                View Target URL
              </a>
            )}
          </div>
        </aside>
      </section>

      {/* Related Books Section */}
      {recommendations && recommendations.length > 0 && (
        <section className="border-t border-ink/10 pt-12">
          <h2 className="mb-6 text-2xl font-bold tracking-tight text-ink">Related Books</h2>
          <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
            {recommendations.map((recBook) => (
              <BookCard key={recBook.id} book={recBook} />
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
