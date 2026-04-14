from rest_framework import serializers, status
from rest_framework.response import Response
from rest_framework.views import APIView

from services.rag.pipeline import answer_book_question


from .models import ChatSession, ChatMessage
import uuid

class QuestionSerializer(serializers.Serializer):
    question = serializers.CharField()
    book_id = serializers.IntegerField(required=False, allow_null=True)
    session_id = serializers.UUIDField(required=False, allow_null=True)

class BookQuestionView(APIView):
    def post(self, request) -> Response:
        serializer = QuestionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        question = serializer.validated_data["question"]
        book_id = serializer.validated_data.get("book_id")
        session_id = serializer.validated_data.get("session_id")
        
        # Load or create session
        if session_id and ChatSession.objects.filter(id=session_id).exists():
            session = ChatSession.objects.get(id=session_id)
        else:
            session = ChatSession.objects.create(book_id=book_id)
            
        # Log User Question
        ChatMessage.objects.create(session=session, role="user", content=question)

        # Pull recent chat history (last 5 messages)
        history = list(session.messages.order_by("-created_at")[:5])
        history.reverse()
        history_context = [{"role": msg.role, "content": msg.content} for msg in history]

        result = answer_book_question(
            question=question,
            book_id=book_id,
            history_context=history_context
        )
        
        # Log Assistant Answer
        ChatMessage.objects.create(session=session, role="assistant", content=result["answer"])
        
        result["session_id"] = session.id
        return Response(result, status=status.HTTP_200_OK)
