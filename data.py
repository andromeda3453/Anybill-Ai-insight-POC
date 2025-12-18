import pandas as pd
from datetime import datetime, timedelta

# Dummy Tax Data for Anybill POC
# This data is used for demonstration purposes only and does not represent real tax records.

def get_dummy_data():
    """
    Generates a list of dictionaries representing dummy tax data.
    Fields: jurisdiction, tax_type, amount, due_date, status, period, payment_date
    """
    today = datetime.now()
    
    data = [
        {
            "jurisdiction": "California",
            "tax_type": "Sales Tax",
            "amount": 1250.50,
            "due_date": (today + timedelta(days=10)).strftime("%Y-%m-%d"),
            "status": "DUE",
            "period": "Q4",
            "payment_date": None
        },
        {
            "jurisdiction": "New York",
            "tax_type": "Payroll Tax",
            "amount": 3400.00,
            "due_date": (today - timedelta(days=5)).strftime("%Y-%m-%d"),
            "status": "LATE",
            "period": "Q3",
            "payment_date": None
        },
        {
            "jurisdiction": "Texas",
            "tax_type": "Franchise Tax",
            "amount": 500.00,
            "due_date": (today - timedelta(days=30)).strftime("%Y-%m-%d"),
            "status": "PAID",
            "period": "Q2",
            "payment_date": (today - timedelta(days=35)).strftime("%Y-%m-%d")
        },
        {
            "jurisdiction": "Florida",
            "tax_type": "Sales Tax",
            "amount": 890.75,
            "due_date": (today + timedelta(days=15)).strftime("%Y-%m-%d"),
            "status": "DUE",
            "period": "Q4",
            "payment_date": None
        },
        {
            "jurisdiction": "Illinois",
            "tax_type": "Income Tax",
            "amount": 2100.00,
            "due_date": (today - timedelta(days=2)).strftime("%Y-%m-%d"),
            "status": "LATE",
            "period": "Q3",
            "payment_date": None
        },
        {
            "jurisdiction": "California",
            "tax_type": "Payroll Tax",
            "amount": 1500.00,
            "due_date": (today + timedelta(days=5)).strftime("%Y-%m-%d"),
            "status": "DUE",
            "period": "Q4",
            "payment_date": None
        },
        {
            "jurisdiction": "Washington",
            "tax_type": "B&O Tax",
            "amount": 450.25,
            "due_date": (today - timedelta(days=45)).strftime("%Y-%m-%d"),
            "status": "PAID",
            "period": "Q2",
            "payment_date": (today - timedelta(days=50)).strftime("%Y-%m-%d")
        },
        {
            "jurisdiction": "New Jersey",
            "tax_type": "Sales Tax",
            "amount": 1100.00,
            "due_date": (today + timedelta(days=20)).strftime("%Y-%m-%d"),
            "status": "DUE",
            "period": "Q4",
            "payment_date": None
        }
    ]
    return data

def get_dataframe():
    """
    Returns the dummy data as a pandas DataFrame.
    """
    return pd.DataFrame(get_dummy_data())

if __name__ == "__main__":
    # Quick test to verify data generation
    df = get_dataframe()
    print("Dummy Tax Data Sample:")
    print(df.head())
    print("\nData Types:")
    print(df.dtypes)
