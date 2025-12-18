from typing import List, Optional, Dict
import json

# APPROVED QUERY INTENTS (STRICT)
# This list defines the only allowed actions the AI can request.
# Any intent outside this list will be rejected by the backend.

APPROVED_INTENTS = [
    "GET_DUE_TAXES",
    "GET_LATE_FILINGS",
    "GET_UPCOMING_DEADLINES",
    "GET_TAX_SUMMARY_BY_PERIOD"
]

def validate_intent_json(intent_json_str: str) -> Dict:
    """
    Validates the JSON output from the AI.
    Ensures it contains a valid 'intent' field from the approved list.
    
    Returns:
        Dict: The parsed and validated intent object.
    Raises:
        ValueError: If the JSON is invalid or the intent is not approved.
    """
    try:
        # Clean up potential markdown formatting if Gemini includes it
        cleaned_str = intent_json_str.strip()
        if cleaned_str.startswith("```json"):
            cleaned_str = cleaned_str[7:]
        if cleaned_str.endswith("```"):
            cleaned_str = cleaned_str[:-3]
        cleaned_str = cleaned_str.strip()
        
        intent_data = json.loads(cleaned_str)
        
        if "error" in intent_data:
            return intent_data
            
        if "intent" not in intent_data:
            raise ValueError("Missing 'intent' field in AI response.")
            
        if intent_data["intent"] not in APPROVED_INTENTS:
            return {"error": "UNSUPPORTED_ACTION"}
            
        return intent_data
        
    except json.JSONDecodeError:
        raise ValueError("AI output is not valid JSON.")
    except Exception as e:
        raise ValueError(f"Intent validation failed: {str(e)}")

def get_intent_schema_prompt() -> str:
    """
    Returns a string describing the allowed intents and the required JSON format.
    Used in the AI prompt to ensure structured output.
    """
    return f"""
    You are an intent translation layer. Your job is to map user questions to a specific query intent.
    
    ALLOWED_INTENTS:
    {", ".join(APPROVED_INTENTS)}
    
    If the question cannot be mapped to one of these intents, return:
    {{ "error": "UNSUPPORTED_ACTION" }}
    
    OUTPUT FORMAT (JSON ONLY):
    {{
        "intent": "INTENT_NAME",
        "parameters": {{}} # Optional parameters if needed
    }}
    
    Rules:
    - Output valid JSON only.
    - Never generate SQL.
    - Never generate free-form answers.
    - Do not explain your reasoning.
    """
