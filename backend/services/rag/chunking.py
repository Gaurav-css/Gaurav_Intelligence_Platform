import logging
import os
import json
from typing import List

from openai import OpenAI
import tiktoken

from apps.books.models import Book, BookChunk

logger = logging.getLogger(__name__)


def chunk_text(text: str, chunk_size: int = 400, overlap: int = 50) -> List[str]:
    """
    Rigorously chunks text into overlapping segments using tiktoken.
    """
    if not text:
        return []
        
    try:
        encoder = tiktoken.get_encoding("cl100k_base")
        tokens = encoder.encode(text)
    except Exception as e:
        logger.warning(f"Tiktoken encoding failed: {e}. Falling back to standard string split.")
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            if chunk:
                chunks.append(chunk)
        return chunks

    chunks = []
    for i in range(0, len(tokens), chunk_size - overlap):
        chunk_tokens = tokens[i:i + chunk_size]
        chunk_text = encoder.decode(chunk_tokens)
        if chunk_text.strip():
            chunks.append(chunk_text)
            
    return chunks


def chunk_and_embed_book(book: Book) -> None:
    """
    Generates chunks and embeddings for a book using OpenAI's embedding model.
    The numeric vector is serialized into the metadata JSONfield to prevent 
    requiring a separate vector database instance just for this assessment.
    """
    BookChunk.objects.filter(book=book).delete()
    
    full_text = f"Title: {book.title}\nAuthor: {book.author}\n\nDescription:\n{book.description}\n\nSummary:\n{book.summary}"
    chunks = chunk_text(full_text)
    
    if not chunks:
        logger.warning(f"No textual content extracted to chunk for book {book.id}.")
        return

    api_key = os.environ.get("OPENAI_API_KEY")
    api_base = os.environ.get("OPENAI_API_BASE")
    
    if not api_key:
        logger.warning("OPENAI_API_KEY missing. Storing chunks without embeddings.")
        _save_chunks_without_vectors(book, chunks)
        return

    try:
        client = OpenAI(api_key=api_key, base_url=api_base)
        model_name = os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
        
        response = client.embeddings.create(input=chunks, model=model_name)
        
        book_chunks = []
        for index, item in enumerate(response.data):
            # We store the vector directly in metadata dict to avoid schema changes
            meta = {"vector": item.embedding}
            bc = BookChunk(
                book=book,
                chunk_index=index,
                content=chunks[index],
                metadata=meta,
                embedding_key=f"embed_{book.id}_{index}"
            )
            book_chunks.append(bc)
            
        BookChunk.objects.bulk_create(book_chunks)
        logger.info(f"Successfully processed {len(book_chunks)} embedded chunks for book {book.id}.")
        
    except Exception as e:
        logger.error(f"Failed to generate embeddings: {e}. Storing scalar chunks only.")
        _save_chunks_without_vectors(book, chunks)


def _save_chunks_without_vectors(book: Book, chunks: List[str]) -> None:
    """Fallback function for when API fails."""
    book_chunks = [
        BookChunk(book=book, chunk_index=i, content=chunk)
        for i, chunk in enumerate(chunks)
    ]
    BookChunk.objects.bulk_create(book_chunks)
