from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/books/", include("apps.books.urls")),
    path("api/qa/", include("apps.qa.urls")),
]
