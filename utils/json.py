# utils/json.py

import json

def json_parse(response_text:str) -> dict:
    """
    Attempts to parse JSON safely; falls back to raw output in 'content' if failed.

    LLM output isn't always perfect JSON. This makes sure we don't crash
    if it messes up the formatting.
    """
    try:
        # Try to parse it normally
        result = json.loads(response_text)
    except Exception:
        # If it fails, just wrap the bad text in a simple dict
        result = {"content": response_text}
    return result