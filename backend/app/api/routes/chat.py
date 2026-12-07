
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.llm_service import generate_response


router = APIRouter()


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    question: str
    answer: str


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    answer = generate_response(request.question)

    return ChatResponse(
        question=request.question,
        answer=answer,
    )
