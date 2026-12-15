
import ollama

from app.services.classifier import classify_request
from app.tools.insurance_tools import (
    search_policy_tool,
    check_eligibility_tool,
    get_claim_status_tool,
)
from app.tools.tool_definitions import tools
import os
from dotenv import load_dotenv
from app.core.config import settings
load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME") or ""

import logging

logger = logging.getLogger(__name__)

logger.info("Agent service started")
logger.warning("This is a test warning")
logger.error("This is a test error")

def run_agent(question: str):
    # Step 1: Classify the customer request
    category = classify_request(question)

    if category == "greeting":
        return {
            "answer": "Hello! How can I help you with your health insurance today?"
        }

    if category == "out_of_scope":
        return {
            "answer": "I can help with health insurance questions, policies, eligibility and claims. Your request is outside my scope."
        }

    if category == "unknown":
        return {
            "answer": "Could you please clarify your question? I can help with health insurance policies, eligibility and claims."
        }

    if category == "unclear":
        return {
            "answer": "Could you please clarify what help you need? I can assist with health insurance policies, eligibility and claims."
        }

    # Step 2: First LLM call - send question and available tools
    response = ollama.chat(
        model=settings.model_name,
        
        messages=[
          
            {
                "role": "system",
                "content": """
                Language Policy:
                - Respond only in English.
                - Never respond in Telugu, Hindi, or any other language.
                - Do not translate the customer's question.
                - Use clear, simple English.
                - If the customer requests another language,
                politely explain that only English is supported.
                """
            },
            {
                "role": "user",
                "content": question
            }
        ],
        tools=tools
    )

    # Step 3: Check whether the LLM requested a tool
    if not response.message.tool_calls:
        return {
            "answer": "I couldn't retrieve verified insurance information. Please try again."
        }

    # Step 4: Extract the selected tool and its arguments
    tool_call = response.message.tool_calls[0]
    tool_arguments = tool_call.function.arguments
    tool_name = tool_call.function.name
    print("SELECTED TOOL:", tool_name)
    print("TOOL ARGUMENTS:", tool_arguments)

    # Step 5: Execute the selected tool
    if tool_name == "search_policy_tool":
        result = search_policy_tool(**tool_arguments)

    elif tool_name == "check_eligibility_tool":
        result = check_eligibility_tool(**tool_arguments)

    elif tool_name == "get_claim_status_tool":
        result = get_claim_status_tool(**tool_arguments)

    else:
        return {
            "answer": "The requested operation is not supported."
        }

    # print("TOOL RESULT:", result)
    logger.info("Tool executed successfully: %s", tool_name)

    # Step 6: Second LLM call - provide the tool result
    final_response = ollama.chat(
        model=settings.model_name,
        messages=[
            {
                "role": "user",
                "content": question
            },
            response.message,
            {
                "role": "tool",
                "tool_name": tool_name,
                "content": str(result)
            }
        ]
    )

    # Step 7: Return the final answer
    answer = final_response.message.content or ""
    return {"answer": answer}
