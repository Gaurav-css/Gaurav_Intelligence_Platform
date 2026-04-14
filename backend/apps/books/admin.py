from django.contrib import admin

from .models import Book, BookChunk


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "rating", "genre", "created_at")
    search_fields = ("title", "author", "genre")


@admin.register(BookChunk)
class BookChunkAdmin(admin.ModelAdmin):
    list_display = ("book", "chunk_index", "embedding_key")
    search_fields = ("book__title",)
