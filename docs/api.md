# API Starter Documentation

## Base URL

`/api`

## Books

### `GET /books/`

Returns all uploaded books for the dashboard listing page.

### `GET /books/{id}/`

Returns full details for one book, including generated insights and stored chunks.

### `GET /books/{id}/related/`

Returns recommended related books and a short reason for each match.

### `POST /books/upload/`

Imports or processes a book from a URL.

Sample request:

```json
{
  "source_url": "https://example.com/books/monsoon-letters"
}
```

## Q&A

### `POST /qa/ask/`

Runs the RAG workflow and returns an answer with source citations.

Sample request:

```json
{
  "question": "Summarize the main theme of the book.",
  "book_id": 1
}
```

Sample response shape:

```json
{
  "question": "Summarize the main theme of the book.",
  "answer": "The book focuses on ...",
  "sources": [
    {
      "book_id": 1,
      "title": "Monsoon Letters",
      "snippet": "An intergenerational family drama..."
    }
  ]
}
```
