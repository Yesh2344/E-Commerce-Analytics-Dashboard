import pandas as pd

def load_data() -> pd.DataFrame:
    try:
        customer_data = pd.read_csv("data/customers.csv")
        order_data = pd.read_csv("data/orders.csv")
        return customer_data, order_data
    except FileNotFoundError:
        raise ValueError("Data files not found")

def load_conversion_funnel_data() -> pd.DataFrame:
    try:
        data = pd.read_csv("data/conversion_funnel.csv")
        return data
    except FileNotFoundError:
        raise ValueError("Conversion funnel data file not found")

def load_customer_segments_data() -> pd.DataFrame:
    try:
        data = pd.read_csv("data/customer_segments.csv")
        return data
    except FileNotFoundError:
        raise ValueError("Customer segments data file not found")

def load_revenue_breakdown_data() -> pd.DataFrame:
    try:
        data = pd.read_csv("data/revenue_breakdown.csv")
        return data
    except FileNotFoundError:
        raise ValueError("Revenue breakdown data file not found")