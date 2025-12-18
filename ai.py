import os
import google.generativeai as genai
from intents import get_intent_schema_prompt, validate_intent_json
import pandas as pd

# AI Integration Layer
# This module handles all interactions with the Gemini LLM.
# It is used for:
# 1. Translating natural language questions into structured intents.
# 2. Summarizing structured data returned from the backend.

# Initialize Gemini
# Note: In a real app, the API key should be stored in environment variables.
# For this POC, we assume it's available via os.environ.get("GOOGLE_API_KEY")
api_key = os.environ.get("GOOGLE_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')
else:
    model = None

def translate_to_intent(user_query: str):
    """
    Uses Gemini to translate a user question into a structured intent JSON.
    """
    if not model:
        return {"error": "API_KEY_MISSING"}
        
    prompt = f"""
    {get_intent_schema_prompt()}
    
    USER QUESTION: "{user_query}"
    
    YOUR RESPONSE (JSON ONLY):
    """
    
    try:
        response = model.generate_content(prompt)
        intent_json_str = response.text
        return validate_intent_json(intent_json_str)
    except Exception as e:
        return {"error": f"AI_TRANSLATION_FAILED: {str(e)}"}

def summarize_data(query_result, user_query: str):
    """
    Passes ONLY the structured query result to Gemini for summarization.
    """
    if not model:
        return "Error: Gemini API key not configured. Please set GOOGLE_API_KEY."
        
    if isinstance(query_result, pd.DataFrame):
        if query_result.empty:
            return "No records were found matching your request."
        data_str = query_result.to_string()
    else:
        data_str = str(query_result)
        
    prompt = f"""
    You are a compliance-focused AI assistant for Anybill.
    Your task is to summarize the following structured tax data in response to the user's question.
    
    USER QUESTION: "{user_query}"
    
    STRUCTURED DATA:
    {data_str}
    
    RULES:
    - Summarize the data in plain English.
    - Be concise and professional.
    - Avoid speculation.
    - Avoid adding facts not present in the data.
    - If the data is empty, state that no records were found.
    - Label your response clearly as: "AI-generated, read-only summary"
    
    SUMMARY:
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: AI summarization failed. {str(e)}"
