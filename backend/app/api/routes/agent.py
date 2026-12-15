
from fastapi import APIRouter
from pydantic import BaseModel
from fastapi import APIRouter, Depends
from app.core.dependencies import get_agent_service
from app.services.agent_service import run_agent
from pydantic import BaseModel, Field
agent_router = APIRouter()


class ChatRequest(BaseModel):
    question: str = Field(min_length=3, max_length=2000)



@agent_router.post("/agent-test")
def agent_test(
    request: ChatRequest,
    agent_service=Depends(get_agent_service)
    ):
    return agent_service(request.question)
