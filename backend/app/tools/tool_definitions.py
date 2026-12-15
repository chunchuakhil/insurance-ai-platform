# ______tool definition available to the LLM___________
tools = [
    {
        "type": "function",
        "function": {
            "name": "search_policy_tool",
            "description": "Search insurance policy information",
            "parameters": {
                "type": "object",
                "properties": {"question": {"type": "string"}},
                "required": ["question"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_eligibility_tool",
            "description": "Check customer insurance eligibility",
            "parameters": {
                "type": "object",
                "properties": {"customer_age": {"type": "integer"}},
                "required": ["customer_age"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_claim_status_tool",
            "description": "Retrieve the current status of an insurance claim",
            "parameters": {
                "type": "object",
                "properties": {"claim_id": {"type": "string"}},
                "required": ["claim_id"],
            },
        },
    },
]
