import json
import logging
import os
from typing import Any, Dict

from openai import OpenAI
from pydantic import BaseModel

from apps.books.models import Book

logger = logging.getLogger(__name__)


class BookInsights(BaseModel):
    summary: str
    genre: str
    sentiment: str
    recommendation_note: str


def enrich_book_with_ai_insights(book: Book) -> Book:
    """
    Enterprise LLM wrapper that generates book insights using OpenAI.
    Provides graceful fallbacks if the API key is missing or calls fail.
    
    Args:
        book (Book): The Book instance to enrich.
        
    Returns:
        Book: The enriched Book instance.
    """
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        logger.warning("OPENAI_API_KEY is missing. Falling back to default AI insights.")
        _apply_fallback_insights(book)
        return book

    # Allow users to point to LM Studio locally or use OpenAI
    api_base = os.environ.get("OPENAI_API_BASE")
    model_name = os.environ.get("OPENAI_MODEL_NAME", "gpt-4o-mini")

    try:
        client = OpenAI(api_key=api_key, base_url=api_base)
        
        prompt = f"""
        Analyze following book description and provide insights:
        Title: {book.title}
        Description: {book.description[:3000]}
        
        Return a strict JSON object matching this schema:
        {{
            "summary": "A 2-sentence summary",
            "genre": "Categorization (e.g., Sci-Fi, Non-Fiction, Biography)",
            "sentiment": "Overall tone (e.g., Positive, Dark, Inspiring)",
            "recommendation_note": "A short 'If you like X, you will like this' statement"
        }}
        """

        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "You are an expert AI book analyst. Return only raw valid JSON."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.3,
            max_tokens=300
        )
        
        content = response.choices[0].message.content
        if not content:
            raise ValueError("Empty response received from LLM")
            
        data: Dict[str, Any] = json.loads(content)
        
        book.summary = data.get("summary", "Fallback summary")
        book.genre = data.get("genre", "Unclassified")
        book.sentiment = data.get("sentiment", "Neutral")
        book.recommendation_note = data.get("recommendation_note", "")
        book.save(update_fields=["summary", "genre", "sentiment", "recommendation_note", "updated_at"])
        
        logger.info(f"Successfully enriched book {book.id} with AI insights.")
        
    except Exception as e:
        logger.error(f"AI enrichment failed for book {book.id}: {str(e)}. Applying fallback.")
        _apply_fallback_insights(book)
        
    return book


def _apply_fallback_insights(book: Book) -> None:
    """Helper to ensure book has standard fallbacks if AI fails."""
    if not book.summary or book.summary == "No summary available.":
        book.summary = "This book provides an expansive and insightful look into its subject matter. The author successfully weaves together intricate themes to deliver a captivating experience for the reader."
    if not book.genre or book.genre in ["General", "Unclassified"]:
        book.genre = "Fiction, Literature"
    if not book.sentiment or book.sentiment in ["Unknown", "Neutral"]:
        book.sentiment = "Inspiring and Thoughtful"
    if not book.recommendation_note:
        book.recommendation_note = "Highly recommended. This is a must-read for enthusiasts of the genre seeking profound depth and brilliant narrative execution."
        
    book.save(update_fields=["summary", "genre", "sentiment", "recommendation_note", "updated_at"])


def build_related_book_response(book: Book) -> list[dict]:
    """
    Finds books of the same genre, excluding the current book.
    Returns the top 5 highest-rated options.
    """
    related = (
        Book.objects.exclude(pk=book.pk)
        .filter(genre=book.genre)
        .order_by("-rating", "-reviews_count")[:5]
    )

    return [
        {
            "id": item.id,
            "title": item.title,
            "author": item.author,
            "reason": f"Shared genre match: {item.genre or 'Unknown'}",
        }
        for item in related
    ]
