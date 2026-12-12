


# ____________list of tools_______________
def search_policy_tool(question: str):
    return "Knee replacement is covered. Waiting period: 24 months. Pre-authorization required."

def check_eligibility_tool(customer_age: int):
    if customer_age >= 18:
        return "Customer is eligible."
    return "Customer is not eligible."

def get_claim_status_tool(claim_id: str):
    return "Claim status: Under review."
