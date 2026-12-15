from fastapi import FastAPI

from app.api.routes.agent import agent_router
from app.core.exception_handlers import global_exception_handler
from app.core.logging_config import setup_logging

setup_logging()
app = FastAPI(title="Insurance AI Platform", version="1.0.0")
# ____registe the handlers______
app.add_exception_handler(Exception, global_exception_handler)

# ______register the routers______
app.include_router(agent_router)

# ___customer routes______
from app.api.routes.customer import customer_router

app.include_router(customer_router)


@app.get("/")
def home():
    return {"message": "Insurance AI Platform is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/test-error")
def test_error():
    raise ValueError("This is an intentional test error")
