import json
import re


def clean_ai_response(text):
    """
    Cleans Gemini raw text response
    Removes markdown, code blocks, extra spaces
    """
    if not text:
        return ""

    # Remove json  or  blocks
    text = re.sub(r".*?```", "", text, flags=re.DOTALL)

    # Remove leading/trailing spaces
    return text.strip()


def parse_ai_json(text):
    """
    Safely parse AI JSON output
    Returns dict or empty structure if failed
    """
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {
            "questions": [],
            "error": "AI response format error"
        }


def api_response(success=True, data=None, message=""):
    """
    Standard API response format
    """
    return {
        "success": success,
        "message": message,
        "data": data
    }


def limit_text_length(text, max_words=3000):
    """
    Limit text length to avoid token overflow
    """
    words = text.split()
    return " ".join(words[:max_words])