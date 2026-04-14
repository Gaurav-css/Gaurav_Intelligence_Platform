import Link from "next/link";

export function BookCard({ book }) {
  return (
    <article className="group flex h-full flex-col overflow-hidden rounded-2xl border border-ink/5 bg-white/60 p-6 shadow-[0_4px_24px_rgba(0,0,0,0.02)] backdrop-blur-md transition-all duration-300 hover:border-ink/15 hover:shadow-[0_8px_32px_rgba(0,0,0,0.06)]">
      <div className="flex items-start justify-between gap-3">
        <div>
          <span className="inline-flex rounded-full bg-brass/10 px-2.5 py-0.5 text-xs font-medium uppercase tracking-wider text-brass">
            {book.genre || "Uncategorized"}
          </span>
          <h2 className="mt-3 text-xl font-bold tracking-tight text-ink line-clamp-2">
            {book.title}
          </h2>
          <p className="mt-1 text-sm font-medium text-ink/60">
            {book.author || "Unknown Author"}
          </p>
        </div>
        <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-full bg-rust/10 font-bold text-rust">
          {book.rating || "—"}
        </div>
      </div>

      <div className="mt-6 flex-1">
        <p className="text-sm leading-relaxed text-ink/75 line-clamp-3">
          {book.description || book.summary || "Description pending enrichment pipeline execution."}
        </p>
      </div>

      <div className="mt-6 flex items-center justify-between border-t border-ink/5 pt-4">
        <div className="text-xs font-medium text-ink/50">
          {book.reviews_count ? `${book.reviews_count.toLocaleString()} reviews` : "No reviews"}
        </div>
        <div className="flex gap-4">
          {book.book_url && (
            <a 
              href={book.book_url} 
              target="_blank" 
              rel="noreferrer" 
              className="text-sm font-semibold text-ink/60 transition-colors hover:text-rust"
            >
              Source
            </a>
          )}
          <Link
            href={`/books/${book.id}`}
            className="text-sm font-semibold text-pine transition-colors hover:text-pine/80"
          >
            Details &rarr;
          </Link>
        </div>
      </div>
    </article>
  );
}
