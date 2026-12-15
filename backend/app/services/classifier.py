import json
import ollama
import os
from dotenv import load_dotenv
from app.core.config import settings

load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME") or ""

# _______request classification___________
def classify_request(question: str):

    response = ollama.chat(
        model=settings.model_name,
        messages=[
            {
                "role": "system",
                "content": """
                Language Support Policy:

                        - The application supports English only.
                        - Accept requests written in English.
                        - Reject requests written in Telugu, Hindi, or other languages.
                        - Reject transliterated regional languages such as
                        "mokalla operation cover avatunda".
                        - Do not translate or guess the meaning of unsupported languages.

                Classify the customer request into exactly one category:

                greeting: Only classify simple social greetings such as
                            Hi, Hello, Good morning as greeting.

                            "Can you help me?" without specifying the
                            type of help must be classified as unclear.

                insurance: Any question related to health insurance,
           including:
           - Policy coverage
           - Waiting periods
           - Pre-authorization
           - Exclusions
           - Premiums
           - Eligibility
           - Claims
           - Medical procedures and insurance coverage

           Examples:
           "Is knee replacement covered?"
           "What is the waiting period for knee replacement?"
           "Does my policy cover surgery?"
           "How can I check my claim status?"

                out_of_scope: Requests completely unrelated to insurance.

                unclear: Requests where the customer's intention
                        is ambiguous or insufficient information is provided.
                IMPORTANT:
                    - You must use only the four category names defined above.
                    - Never create a new category.
                    - For claim status, claim ID, claim tracking,
                    classify the request as insurance.
                Return only valid JSON:
                {"category": "insurance"}
                """
            },
            {
                "role": "user",
                "content": question
            }
        ],
        format="json",
        think=False
    )
    # print("CLASSIFIER RAW OUTPUT:", response.message.content)
    print("FULL CLASSIFIER RESPONSE:", response.message.model_dump())

    try:
        result = json.loads(response.message.content or "{}")
        category = result.get("category")
        if category in ["greeting", "insurance", "out_of_scope", "unclear"]:
            return category

        return "unknown"

    except (json.JSONDecodeError, AttributeError):
        return "unknown"
