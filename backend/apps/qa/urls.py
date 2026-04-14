from django.urls import path

from .views import BookQuestionView

urlpatterns = [
    path("ask/", BookQuestionView.as_view(), name="book-question"),
]
