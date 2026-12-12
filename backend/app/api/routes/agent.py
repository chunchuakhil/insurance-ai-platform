
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.agent_service import run_agent

agent_router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@agent_router.post("/agent-test")
def agent_test(request: ChatRequest):
    return run_agent(request.question)
