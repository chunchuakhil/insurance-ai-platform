
import ollama

from app.config import LLM_MODEL




POLICY_SEARCH_TOOL = {
    "type": "function",
    "function": {
        "name": "search_policy",
        "description": "Search the insurance policy for relevant coverage information.",
        "parameters": {
            "type": "object",
            "required": ["question"],
            "properties": {
                "question": {
                    "type": "string",
                    "description": "The customer's insurance policy question.",
                }
            },
        },
    },
}


def request_tool_call(question: str):
    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an insurance assistant. "
                    "For policy coverage questions, use the search_policy tool. "
                    "Do not guess policy coverage."
                ),
            },
            {"role": "user", "content": question},
        ],
        tools=[POLICY_SEARCH_TOOL],
        think=False,
    )

    return response
