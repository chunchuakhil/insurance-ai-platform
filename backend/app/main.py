
from fastapi import FastAPI

from app.api.routes.agent import agent_router

app = FastAPI(
    title="Insurance AI Platform",
    version="1.0.0"
)

app.include_router(agent_router)


@app.get("/")
def home():
    return {"message": "Insurance AI Platform is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}
