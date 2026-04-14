from rest_framework import serializers

from .models import Book, BookChunk


class BookChunkSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookChunk
        fields = ["id", "chunk_index", "content", "embedding_key", "metadata"]


class BookListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "author",
            "rating",
            "reviews_count",
            "description",
            "book_url",
            "genre",
            "summary",
            "sentiment",
        ]


class BookDetailSerializer(serializers.ModelSerializer):
    chunks = BookChunkSerializer(many=True, read_only=True)

    class Meta:
        model = Book
        fields = [
            "id",
            "title",
            "author",
            "rating",
            "reviews_count",
            "description",
            "book_url",
            "image_url",
            "genre",
            "summary",
            "sentiment",
            "recommendation_note",
            "source_site",
            "created_at",
            "updated_at",
            "chunks",
        ]


class BookUploadSerializer(serializers.Serializer):
    source_url = serializers.URLField(required=False)
    title = serializers.CharField(required=False)
    author = serializers.CharField(required=False, allow_blank=True)
    description = serializers.CharField(required=False, allow_blank=True)
    book_url = serializers.URLField(required=False)

    def validate(self, attrs):
        if not attrs.get("source_url") and not attrs.get("book_url"):
            raise serializers.ValidationError("Provide either source_url or book_url.")
        return attrs

class BulkUploadSerializer(serializers.Serializer):
    urls = serializers.ListField(child=serializers.URLField(), min_length=1, max_length=20)
