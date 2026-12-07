
import ollama

from app.config import LLM_MODEL




def generate_response(question: str) -> str:
    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": question,
            }
        ],
    )

    content = response.message.content

    if content is None:
        raise ValueError("LLM returned an empty response")

    return content
