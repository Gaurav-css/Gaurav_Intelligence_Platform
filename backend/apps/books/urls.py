from django.urls import path
from .views import BookDetailView, BookIngestView, BookListView, RelatedBooksView, BulkIngestView, ClearCorpusView

urlpatterns = [
    path("", BookListView.as_view(), name="book-list"),
    path("upload/", BookIngestView.as_view(), name="book-upload"),
    path("upload/bulk/", BulkIngestView.as_view(), name="book-upload-bulk"),
    path("clear/", ClearCorpusView.as_view(), name="clear-corpus"),
    path("<int:pk>/", BookDetailView.as_view(), name="book-detail"),
    path("<int:pk>/related/", RelatedBooksView.as_view(), name="book-related"),
]
