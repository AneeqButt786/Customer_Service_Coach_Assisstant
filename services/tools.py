from agents import function_tool

REFUND_POLICY = "Refunds are only permitted within 30 days of purchase. Exceptions require manager approval. Digital goods are non-refundable after download."

@function_tool
def check_policy(message: str) -> str:
    """Checks if the suggested response violates the company refund policy."""
    if "refund" in message.lower() and "40 days" in message.lower():
        return "Potential policy violation: Refund window is 30 days."
    if "refund" in message.lower():
        return "Refund mentioned, but no clear violation detected."
    return "No refund mentioned; policy not triggered."

@function_tool
def analyze_tone(message: str) -> str:
    """Assesses the tone of the message: empathetic, neutral, harsh."""
    if any(x in message.lower() for x in ["calm", "understand", "happy to help", "appreciate"]):
        return "Tone is empathetic and calming."
    elif any(x in message.lower() for x in ["angry", "ridiculous", "not our fault", "you should have"]):
        return "Tone may be defensive or harsh."
    return "Tone is neutral but could be warmer."

@function_tool
def suggest_response(customer_message: str) -> str:
    """Returns a suggested calm, policy-aware response for a CS agent to send."""
    return "Thank you for reaching out. I completely understand your concern. While our standard policy allows refunds within 30 days of purchase, I would be happy to explore any alternatives for you. Let me check with our team and get back shortly."
