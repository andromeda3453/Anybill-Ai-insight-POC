import streamlit as st
import pandas as pd
from ai import translate_to_intent, summarize_data
from queries import execute_query
import os

# Anybill AI Insight POC - Streamlit UI
# This application demonstrates a safe, intent-based AI architecture.

st.set_page_config(page_title="Anybill AI Insight POC", layout="wide")

# --- Sidebar: Architecture Explanation ---
with st.sidebar:
    st.title("🛡️ Safe AI Architecture")
    st.markdown("""
    This POC demonstrates a **read-only** AI assistant with strict guardrails.
    
    **How it works:**
    1. **Intent Translation:** AI maps your question to an *approved* intent.
    2. **Backend Query:** A pure Python function executes the query on dummy data.
    3. **Summarization:** AI explains the *returned data only*.
    
    **Safety Features:**
    - ❌ No direct DB access for AI.
    - ❌ No code execution by AI.
    - ❌ No data modification.
    - ✅ Auditable query intents.
    """)
    
    if not os.environ.get("GOOGLE_API_KEY"):
        st.warning("⚠️ GOOGLE_API_KEY not found in environment.")

# --- Main UI ---
st.title("📊 Anybill AI Insight Assistant")
st.info("This is a read-only demo using dummy data. It cannot initiate payments or calculate taxes.")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "data" in message and message["data"] is not None:
            with st.expander("🔍 View details"):
                st.dataframe(message["data"])

# Chat input
if prompt := st.chat_input("Ask about your taxes (e.g., 'What taxes are due?')"):
    # 1. Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Process request
    with st.chat_message("assistant"):
        with st.spinner("Analyzing request..."):
            # Step 1: Translate to Intent
            intent_data = translate_to_intent(prompt)
            
            if "error" in intent_data:
                error_msg = f"I'm sorry, I can't help with that. {intent_data['error']}"
                if intent_data["error"] == "UNSUPPORTED_ACTION":
                    error_msg = "I'm sorry, but I can only help with viewing due taxes, late filings, upcoming deadlines, and tax summaries. I cannot perform actions like making payments or calculating new taxes."
                
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
            else:
                # Step 2: Execute Backend Query
                st.caption(f"Mapped Intent: `{intent_data['intent']}`")
                query_result = execute_query(intent_data)
                
                # Step 3: Summarize Data
                summary = summarize_data(query_result, prompt)
                
                st.markdown(summary)
                
                # Step 4: Show Details Button
                if query_result is not None and not query_result.empty:
                    with st.expander("🔍 View details"):
                        st.dataframe(query_result)
                
                # Save to session state
                st.session_state.messages.append({
                    "role": "assistant", 
                    "content": summary,
                    "data": query_result if query_result is not None and not query_result.empty else None
                })

# --- Footer ---
st.divider()
st.caption("Anybill AI Insight POC | Built for CTO Review | Read-Only & Auditable")
