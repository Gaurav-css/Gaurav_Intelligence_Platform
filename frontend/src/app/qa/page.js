"use client";

import { useState } from "react";
import { askBookQuestion } from "@/lib/api";

export default function QaPage() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event) {
    event.preventDefault();
    if (!question.trim()) return;
    
    setLoading(true);
    try {
      const result = await askBookQuestion({ question });
      setAnswer(result);
    } catch {
      setAnswer({ answer: "An error occurred connecting to the backend. Please ensure the server is running." });
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="grid gap-8 lg:grid-cols-[1fr_1.2fr]">
      {/* Input Panel */}
      <form 
        onSubmit={handleSubmit} 
        className="flex h-fit flex-col rounded-[2rem] border border-ink/5 bg-white/60 p-8 shadow-[0_8px_32px_rgba(0,0,0,0.04)] backdrop-blur-md"
      >
        <div className="space-y-4">
          <p className="text-xs font-bold uppercase tracking-[0.3em] text-pine">
            Intelligent Query Engine
          </p>
          <h1 className="text-3xl font-extrabold tracking-tight text-ink sm:text-4xl">
            Retrieve Grounded Answers
          </h1>
          <p className="text-sm font-medium leading-relaxed text-ink/60">
            The RAG pipeline embeds your query, applies semantic vector search across the corpus, 
            and synthesizes an answer using the retrieved context matrix.
          </p>
        </div>

        <div className="mt-8">
          <textarea
            className="min-h-[160px] w-full resize-none rounded-2xl border border-ink/10 bg-white/50 p-5 text-sm font-medium text-ink placeholder:text-ink/40 shadow-inner outline-none transition focus:border-pine/50 focus:bg-white"
            value={question}
            onChange={(event) => setQuestion(event.target.value)}
            placeholder="e.g., 'What are the main themes of the 1984 novel?' or 'Compare the economic theories found in the ingested literature.'"
          />
        </div>

        <button
          type="submit"
          disabled={loading || !question.trim()}
          className="mt-6 inline-flex w-full items-center justify-center rounded-xl bg-ink py-4 text-sm font-bold text-white shadow-sm transition hover:bg-pine disabled:opacity-50"
        >
          {loading ? (
            <span className="flex items-center gap-2">
              <svg className="h-4 w-4 animate-spin" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" className="opacity-25"></circle><path fill="currentColor" d="M4 12a8 8 0 018-8v8H4z" className="opacity-75"></path></svg>
              Executing RAG Pipeline...
            </span>
          ) : (
            "Synthesize Answer"
          )}
        </button>
      </form>

      {/* Synthesis Output Panel */}
      <div className="flex flex-col rounded-[2rem] bg-ink p-8 text-white shadow-inner">
        <div className="flex items-center justify-between border-b border-white/10 pb-6">
          <p className="text-xs font-bold uppercase tracking-[0.3em] text-white/50">Synthesis Matrix</p>
          {loading && <div className="h-2 w-2 animate-pulse rounded-full bg-pine"></div>}
        </div>

        <div className="mt-8 flex-1">
          {answer ? (
            <div className="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
              <div className="max-w-none text-white/90">
                <p className="text-lg leading-relaxed">{answer.answer}</p>
              </div>

              {answer.sources && answer.sources.length > 0 && (
                <div className="mt-12 space-y-4 rounded-2xl bg-white/5 p-6">
                  <p className="text-xs font-bold uppercase tracking-[0.25em] text-white/40">
                    Grounded Source Citations
                  </p>
                  <div className="grid gap-3">
                    {answer.sources.map((source, index) => (
                      <div key={`${source.book_id}-${index}`} className="group cursor-pointer rounded-xl border border-white/5 bg-white/5 p-4 transition hover:bg-white/10">
                        <p className="font-semibold text-white/90 group-hover:text-pine">{source.title}</p>
                        <p className="mt-2 text-sm leading-relaxed text-white/60 line-clamp-2">{source.snippet}</p>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          ) : (
            <div className="flex h-full flex-col items-center justify-center text-center">
              <svg className="mb-4 h-12 w-12 text-white/10" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth="1">
                <path strokeLinecap="round" strokeLinejoin="round" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 002-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
              </svg>
              <p className="max-w-sm text-sm font-medium leading-relaxed text-white/40">
                The synthesis matrix is idle. Input a semantic query to activate the retrieval and generation pipeline.
              </p>
            </div>
          )}
        </div>
      </div>
    </section>
  );
}
