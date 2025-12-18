import pandas as pd
from data import get_dataframe
from datetime import datetime, timedelta

# Backend Query Layer (Non-AI)
# These functions operate strictly on the dummy data and return structured objects.
# No AI logic is allowed within these functions.

def get_due_taxes():
    """Returns all records where status is 'DUE'."""
    df = get_dataframe()
    result = df[df["status"] == "DUE"]
    return result

def get_late_filings():
    """Returns all records where status is 'LATE'."""
    df = get_dataframe()
    result = df[df["status"] == "LATE"]
    return result

def get_upcoming_deadlines(days=30):
    """Returns records with due dates within the next N days."""
    df = get_dataframe()
    today = datetime.now()
    future_date = today + timedelta(days=days)
    
    # Convert due_date to datetime for comparison
    df["due_date_dt"] = pd.to_datetime(df["due_date"])
    result = df[(df["due_date_dt"] >= today) & (df["due_date_dt"] <= future_date)]
    
    # Drop the temporary datetime column before returning
    return result.drop(columns=["due_date_dt"])

def get_tax_summary_by_period():
    """Returns a summary of tax amounts grouped by period and status."""
    df = get_dataframe()
    summary = df.groupby(["period", "status"])["amount"].sum().reset_index()
    return summary

def execute_query(intent_data):
    """
    Dispatcher function that maps an intent to a backend function.
    This is the only entry point for data access.
    """
    intent = intent_data.get("intent")
    
    if intent == "GET_DUE_TAXES":
        return get_due_taxes()
    elif intent == "GET_LATE_FILINGS":
        return get_late_filings()
    elif intent == "GET_UPCOMING_DEADLINES":
        return get_upcoming_deadlines()
    elif intent == "GET_TAX_SUMMARY_BY_PERIOD":
        return get_tax_summary_by_period()
    else:
        return None

if __name__ == "__main__":
    # Quick test
    print("Due Taxes:")
    print(execute_query({"intent": "GET_DUE_TAXES"}))
    print("\nSummary by Period:")
    print(execute_query({"intent": "GET_TAX_SUMMARY_BY_PERIOD"}))
