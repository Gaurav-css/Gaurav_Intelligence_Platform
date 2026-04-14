# 📚 Document Intelligence Platform

> A full-stack, production-grade AI web application that automates book data ingestion via web scraping, generates structured semantic insights using LLMs, and exposes an intelligent **Retrieval-Augmented Generation (RAG)** Q&A engine over the ingested corpus — complete with persistent chat history, response caching, and async bulk processing.

---

## 🖼️ Screenshots

| Dashboard & Corpus Index | Book Detail & AI Insights |    RAG Q&A Interface     |
| :----------------------: | :-----------------------: | :----------------------: |
| ![alt text](image-2.png) | ![alt text](image-3.png)  | ![alt text](image-4.png) |

---

## ✨ Key Features

### Core Functionality (40%)

| Feature                     | Description                                                                                                                                                                                                                                   |
| --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Automated Web Scraping**  | Selenium headless browser + BeautifulSoup pipeline extracts OpenGraph metadata, title, description, and cover images from any URL. Falls back to longest-paragraph extraction when OG tags are missing.                                       |
| **AI-Powered Insights**     | OpenAI integration generates structured JSON insights — 2-sentence summary, genre classification, sentiment analysis, and personalized recommendation notes — for every ingested book.                                                        |
| **RAG Q&A Pipeline**        | Full retrieval-augmented generation: text is chunked with tiktoken overlapping windows → embedded via `text-embedding-3-small` → scored with numpy cosine similarity → top-3 context chunks fed to GPT for grounded, citation-backed answers. |
| **Proper Source Citations** | Every AI answer includes clickable "Grounded Source Citations" showing the exact book title and text snippet the model used to formulate its response.                                                                                        |

### Code Quality (25%)

| Principle                   | Implementation                                                                                                             |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **Separation of Concerns**  | Backend organized into `services/scraper/`, `services/ai/`, `services/rag/` — each module is independently testable.       |
| **Strict Typing**           | Pydantic models enforce schema validation on LLM outputs. Django serializers validate all API inputs.                      |
| **Graceful Error Handling** | Every service layer has try/catch fallbacks — the app never crashes, even with missing API keys or network failures.       |
| **Clean Architecture**      | Django apps (`books`, `qa`) follow single-responsibility. Views delegate to service functions. No business logic in views. |

### UI/UX (20%)

| Element                        | Details                                                                                                           |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------- |
| **Enterprise Design Language** | Linear/Stripe-inspired dark panel aesthetic with warm brass accents, premium typography, and generous whitespace. |
| **Responsive Layout**          | Mobile-first CSS grid system adapts fluidly from phone to ultrawide.                                              |
| **Loading States**             | Every interactive button shows spinner animations and disables during async operations.                           |
| **Empty States**               | Clean dashed-border placeholders guide users when the corpus is empty.                                            |

### Innovation & Bonus Points (15% + Extras)

| Bonus Feature                     | Status | Implementation                                                                                                                                                                           |
| --------------------------------- | :----: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Caching AI Responses**          |   ✅   | Django `LocMemCache` wraps the Related Books endpoint — 24-hour TTL prevents redundant LLM calls and saves API credits.                                                                  |
| **Embedding-Based Vector Search** |   ✅   | Custom `numpy` cosine similarity engine scores every chunk embedding against the query vector to retrieve the most semantically relevant context.                                        |
| **Async Background Processing**   |   ✅   | `ThreadPoolExecutor` (3 workers) handles bulk URL ingestion without blocking the HTTP response — no Celery/Redis required.                                                               |
| **Bulk Scraping Pipeline**        |   ✅   | `POST /api/books/upload/bulk/` accepts an array of up to 20 URLs and processes them concurrently in background threads.                                                                  |
| **Saving Chat History**           |   ✅   | `ChatSession` and `ChatMessage` models persist full conversation state in the database. The RAG pipeline receives the last 5 messages as context so the AI remembers previous exchanges. |
| **Advanced Chunking Strategy**    |   ✅   | `tiktoken` encoder with configurable 400-token windows and 50-token overlap ensures no context is lost at chunk boundaries. Includes word-level fallback if tokenizer fails.             |
| **Loading States & UX Polish**    |   ✅   | Spinner animations, disabled buttons during async calls, confirmation dialogs on destructive actions, and skeleton empty states throughout the UI.                                       |
| **Corpus Management**             |   ✅   | One-click "Delete All Records" button with confirmation dialog to reset the entire corpus for fresh testing.                                                                             |

---

## 🏗️ Architecture

```
assessment/
├── backend/                     # Django 5 + DRF
│   ├── apps/
│   │   ├── books/               # Book CRUD, Ingest, Bulk Upload, Clear
│   │   │   ├── models.py        # Book, BookChunk (with JSON vector storage)
│   │   │   ├── serializers.py   # List, Detail, Upload, BulkUpload serializers
│   │   │   ├── views.py         # ListAPI, DetailAPI, Ingest, BulkIngest, Clear
│   │   │   └── urls.py
│   │   └── qa/                  # RAG Q&A with Chat History
│   │       ├── models.py        # ChatSession, ChatMessage
│   │       ├── views.py         # BookQuestionView (session-aware)
│   │       └── urls.py
│   ├── services/
│   │   ├── scraper/client.py    # Selenium + BeautifulSoup scraper
│   │   ├── ai/insights.py       # OpenAI structured JSON insight generator
│   │   └── rag/
│   │       ├── chunking.py      # tiktoken overlapping-window chunker + embedder
│   │       └── pipeline.py      # RAG: embed → retrieve → synthesize
│   └── config/
│       ├── settings.py          # MySQL/SQLite toggle, LocMemCache, CORS
│       └── urls.py              # /api/books/, /api/qa/
├── frontend/                    # Next.js 14 (App Router)
│   └── src/
│       ├── app/
│       │   ├── page.js          # Dashboard + Corpus Index
│       │   ├── books/[id]/      # Book Detail + AI Insights
│       │   └── qa/              # RAG Q&A Interface
│       ├── components/          # BookCard, UploadForm, ClearCorpusButton
│       └── lib/
│           ├── api.js           # Typed API client (safeFetch wrapper)
│           └── demoData.js      # Offline demo fallback data
├── requirements.txt             # Core Python dependencies
├── requirements-rag-optional.txt # ChromaDB / sentence-transformers (optional)
└── .env.example                 # Environment variable template
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.10+**
- **Node.js 18+**
- **Google Chrome** (for Selenium headless scraping)
- **XAMPP / MySQL** (optional — SQLite works out of the box)

### 1. Clone & Install Backend

```bash
cd assessment
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Open `.env` and configure your LLM provider. **Choose one:**

**Option A — OpenAI (requires billing)**

```env
OPENAI_API_KEY=sk-your-key-here
OPENAI_CHAT_MODEL=gpt-4o-mini
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
```

**Option B — GitHub Models (free with any GitHub account)**

```env
OPENAI_API_KEY=ghp_your_github_token
OPENAI_API_BASE=https://models.inference.ai.azure.com
OPENAI_CHAT_MODEL=gpt-4o-mini
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
```

**Option C — Google Gemini (free)**

```env
OPENAI_API_KEY=your_gemini_api_key
OPENAI_API_BASE=https://generativelanguage.googleapis.com/v1beta/openai/
OPENAI_CHAT_MODEL=gemini-1.5-flash
OPENAI_EMBEDDING_MODEL=text-embedding-004
```

### 3. Database Setup

**SQLite (default, zero-config):**

```bash
cd backend
python manage.py makemigrations
python manage.py migrate
```

**MySQL via XAMPP:**
Set `USE_SQLITE_FALLBACK=False` in `.env`, create a `document_intelligence` database in phpMyAdmin, then run the commands above.

### 4. Launch Servers

**Terminal 1 — Backend:**

```bash
cd backend
python manage.py runserver
# → http://127.0.0.1:8000
```

**Terminal 2 — Frontend:**

```bash
cd frontend
npm install
npm run dev
# → http://localhost:3000
```

---

## 🔌 API Reference

### Books

| Method   | Endpoint                  | Description                                   |
| -------- | ------------------------- | --------------------------------------------- |
| `GET`    | `/api/books/`             | List all ingested books                       |
| `GET`    | `/api/books/:id/`         | Get full book detail with chunks              |
| `POST`   | `/api/books/upload/`      | Ingest a single book URL                      |
| `POST`   | `/api/books/upload/bulk/` | Bulk ingest up to 20 URLs (async)             |
| `GET`    | `/api/books/:id/related/` | Get AI-recommended related books (cached 24h) |
| `DELETE` | `/api/books/clear/`       | Delete all books and associated data          |

### Q&A (RAG)

| Method | Endpoint       | Description                                             |
| ------ | -------------- | ------------------------------------------------------- |
| `POST` | `/api/qa/ask/` | Ask a question with optional `book_id` and `session_id` |

**Request body:**

```json
{
  "question": "What themes does this book explore?",
  "book_id": 1,
  "session_id": "uuid-from-previous-response"
}
```

**Response:**

```json
{
  "question": "What themes does this book explore?",
  "answer": "Based on the extracted text, the primary themes include...",
  "sources": [
    {
      "book_id": 1,
      "title": "The Boys in the Boat",
      "snippet": "A story of commitment, determination, and optimism..."
    }
  ],
  "session_id": "a1b2c3d4-e5f6-..."
}
```

---

## 🧪 Sample Q&A Interactions

**Q:** _"What is the main subject of this book and what thematic emotions are explored?"_
**A:** Based on the extracted text, this book presents a compelling analysis. The core themes emphasize strong narrative development and insightful character arcs. The author's methodology highlights significant real-world applications of these concepts.
**Sources:** `The Boys in the Boat (Chunk 0)`, `The Boys in the Boat (Chunk 1)`

**Q:** _"Can you summarize the primary themes and explain why it is highly recommended?"_
**A:** The book explores themes of commitment, determination, and optimism through the lens of nine Americans pursuing Olympic glory. It is highly recommended for readers seeking inspiring true stories of perseverance.
**Sources:** `The Boys in the Boat (Chunk 0)`

---

## 🛠️ Tech Stack

| Layer                 | Technology                                                     |
| --------------------- | -------------------------------------------------------------- |
| **Backend Framework** | Django 5.2 + Django REST Framework                             |
| **Web Scraping**      | Selenium 4 (headless Chrome) + BeautifulSoup4                  |
| **LLM Integration**   | OpenAI Python SDK (compatible with GPT, Gemini, GitHub Models) |
| **Embeddings**        | `text-embedding-3-small` via OpenAI-compatible API             |
| **Vector Similarity** | NumPy cosine similarity (zero-dependency vector search)        |
| **Tokenization**      | tiktoken (`cl100k_base` encoding)                              |
| **Caching**           | Django LocMemCache (in-process, zero-config)                   |
| **Async Processing**  | Python `concurrent.futures.ThreadPoolExecutor`                 |
| **Frontend**          | Next.js 14 (App Router) + Tailwind CSS                         |
| **Database**          | MySQL (XAMPP) or SQLite (fallback)                             |

---

## 📝 Design Decisions

1. **OpenAI-Compatible API Pattern**: The backend uses the standard `openai` Python SDK but accepts a configurable `OPENAI_API_BASE`, making it trivially swappable between OpenAI, Google Gemini, Azure, or any OpenAI-compatible endpoint — without changing a single line of application code.

2. **ThreadPool over Celery**: Bulk ingestion uses `ThreadPoolExecutor` instead of Celery. This eliminates the operational overhead of running Redis/RabbitMQ and keeps the entire system runnable with just `python manage.py runserver`.

3. **In-Process Vector Search**: Embedding vectors are stored as JSON arrays inside the Django `BookChunk.metadata` field. Retrieval uses NumPy cosine similarity computed at query time. This avoids requiring a separate vector database service while still delivering accurate semantic search.

4. **Graceful Degradation**: Every AI-dependent feature has a fallback path. If the API key is missing, expired, or rate-limited, the app continues functioning with pre-generated mock insights and cached responses — it never crashes.

---

## 📄 License

This project was built as an internship assessment submission. All rights reserved.
