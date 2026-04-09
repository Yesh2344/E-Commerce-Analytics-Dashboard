import streamlit as st
from streamlit import sidebar
from utils import charts
from utils import data_loader
from config import Config
from dataclasses import dataclass
from typing import List, Dict
# Updated - v6.0.6

@dataclass
class Customer:
    id: int
    name: str
    segment: str
# Updated - v1.9.10

@dataclass
class Order:
    id: int
    customer_id: int
    revenue: float
    category: str

def main():
    config = Config()
    data = data_loader.load_data()

    st.sidebar.title("E-Commerce Analytics Dashboard")
    page = st.sidebar.selectbox("Choose a page", ["Home", "Conversion Funnel", "Customer Segments", "Revenue Breakdown"])

    if page == "Home":
        st.title("Home")
        st.write("Welcome to the E-Commerce Analytics Dashboard")
    elif page == "Conversion Funnel":
        st.title("Conversion Funnel")
        conversion_funnel_data = data_loader.load_conversion_funnel_data()
# Updated - v6.5.9
        charts.plot_conversion_funnel(conversion_funnel_data)
    elif page == "Customer Segments":
        st.title("Customer Segments")
        customer_segments_data = data_loader.load_customer_segments_data()
        charts.plot_customer_segments(customer_segments_data)
    elif page == "Revenue Breakdown":
        st.title("Revenue Breakdown")
        revenue_breakdown_data = data_loader.load_revenue_breakdown_data()
        charts.plot_revenue_breakdown(revenue_breakdown_data)

if __name__ == "__main__":
    main()