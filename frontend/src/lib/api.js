import { demoBooks } from "@/lib/demoData";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "http://127.0.0.1:8000/api";

async function safeFetch(path, options = {}) {
  try {
    const response = await fetch(`${API_BASE_URL}${path}`, {
      ...options,
      cache: "no-store",
      headers: {
        "Content-Type": "application/json",
        ...(options.headers || {})
      }
    });

    if (!response.ok) {
      throw new Error(`Request failed: ${response.status}`);
    }

    return await response.json();
  } catch (err) {
    console.error(`API Call failed for ${path}:`, err);
    throw err;
  }
}

export async function getBooks() {
  try {
    const data = await safeFetch("/books/");
    return data || [];
  } catch {
    return demoBooks;
  }
}

export async function getBookById(id) {
  try {
    const data = await safeFetch(`/books/${id}/`);
    return data || demoBooks[0];
  } catch {
    return demoBooks.find((book) => String(book.id) === String(id)) || demoBooks[0];
  }
}

export async function getRelatedBooks(id) {
  try {
    return await safeFetch(`/books/${id}/related/`);
  } catch {
    return { recommendations: [] };
  }
}

export async function uploadBook(payload) {
  return await safeFetch("/books/upload/", {
    method: "POST",
    body: JSON.stringify(payload)
  });
}

export async function askBookQuestion(payload) {
  try {
    const data = await safeFetch("/qa/ask/", {
      method: "POST",
      body: JSON.stringify(payload)
    });
    return data;
  } catch {
    return {
      question: payload.question,
      answer: "Network error occurred or API is unreachable.",
      sources: []
    };
  }
}

export async function clearCorpus() {
  return await safeFetch("/books/clear/", {
    method: "DELETE"
  });
}
