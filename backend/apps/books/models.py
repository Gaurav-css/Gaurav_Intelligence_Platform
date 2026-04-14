from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255, blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    reviews_count = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)
    book_url = models.URLField(unique=True)
    image_url = models.URLField(blank=True)
    genre = models.CharField(max_length=120, blank=True)
    summary = models.TextField(blank=True)
    sentiment = models.CharField(max_length=80, blank=True)
    recommendation_note = models.TextField(blank=True)
    source_site = models.CharField(max_length=120, default="manual")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.title


class BookChunk(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="chunks")
    chunk_index = models.PositiveIntegerField()
    content = models.TextField()
    embedding_key = models.CharField(max_length=255, blank=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["book_id", "chunk_index"]
        unique_together = ("book", "chunk_index")

    def __str__(self) -> str:
        return f"{self.book.title} [{self.chunk_index}]"
