import re

def score_output(output_text: str):
    """
    Simple scoring rules:
    +1 if output is not empty
    +1 if output length > 50
    +1 if output contains bullet points
    +1 if output contains professional tone keywords
    """

    score = 0

    if output_text and len(output_text.strip()) > 0:
        score += 1

    if len(output_text) > 50:
        score += 1

    if "-" in output_text or "•" in output_text:
        score += 1

    professional_keywords = ["please", "thank", "regards", "sincerely", "professional"]
    if any(word in output_text.lower() for word in professional_keywords):
        score += 1

    return score
