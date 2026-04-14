from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Book
from .serializers import BookDetailSerializer, BookListSerializer, BookUploadSerializer, BulkUploadSerializer
import concurrent.futures
from django.core.cache import cache
from services.ai.insights import build_related_book_response, enrich_book_with_ai_insights
from services.rag.chunking import chunk_and_embed_book
from services.scraper.client import scrape_book_payload


class BookListView(generics.ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookListSerializer


class BookDetailView(generics.RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookDetailSerializer


class RelatedBooksView(APIView):
    def get(self, request, pk: int) -> Response:
        cache_key = f"related_books_{pk}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data)
            
        book = generics.get_object_or_404(Book, pk=pk)
        recommendations = build_related_book_response(book)
        
        response_data = {"book_id": book.id, "recommendations": recommendations}
        cache.set(cache_key, response_data, timeout=60 * 60 * 24) # 24 hrs
        return Response(response_data)


class BookIngestView(APIView):
    def post(self, request) -> Response:
        serializer = BookUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        payload = serializer.validated_data
        scraped = scrape_book_payload(payload.get("source_url") or payload.get("book_url"))
        merged = {**scraped, **payload}

        book, _ = Book.objects.update_or_create(
            book_url=merged["book_url"],
            defaults={
                "title": merged.get("title", ""),
                "author": merged.get("author", ""),
                "description": merged.get("description", ""),
                "rating": merged.get("rating"),
                "reviews_count": merged.get("reviews_count", 0),
                "image_url": merged.get("image_url", ""),
                "source_site": merged.get("source_site", "manual"),
            },
        )

        enrich_book_with_ai_insights(book)
        chunk_and_embed_book(book)

        return Response(BookDetailSerializer(book).data, status=status.HTTP_201_CREATED)


def process_single_book(url: str):
    try:
        scraped = scrape_book_payload(url)
        book, _ = Book.objects.update_or_create(
            book_url=scraped["book_url"],
            defaults={
                "title": scraped.get("title", ""),
                "author": scraped.get("author", ""),
                "description": scraped.get("description", ""),
                "image_url": scraped.get("image_url", ""),
                "source_site": scraped.get("source_site", "manual"),
            },
        )
        enrich_book_with_ai_insights(book)
        chunk_and_embed_book(book)
    except Exception as e:
        print(f"Error processing {url}: {e}")

class BulkIngestView(APIView):
    def post(self, request) -> Response:
        serializer = BulkUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        urls = serializer.validated_data["urls"]
        
        # Fire off non-blocking background threads
        executor = concurrent.futures.ThreadPoolExecutor(max_workers=3)
        for url in urls:
            executor.submit(process_single_book, url)
            
        return Response({"status": "processing", "urls_submitted": len(urls)}, status=status.HTTP_202_ACCEPTED)

class ClearCorpusView(APIView):
    def delete(self, request) -> Response:
        count, _ = Book.objects.all().delete()
        return Response({"message": f"Successfully deleted {count} records."}, status=status.HTTP_200_OK)
