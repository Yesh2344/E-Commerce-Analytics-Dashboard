import plotly.graph_objects as go
import matplotlib.pyplot as plt
import pandas as pd

def plot_conversion_funnel(data: pd.DataFrame):
    fig = go.Figure(data=[go.Funnel(
        y = data["stage"],
        x = data["count"],
        textinfo = "value+percent initial",
        textposition = "inside",
        marker = {"color": ["#ff9900", "#ff9900", "#ff9900", "#ff9900"]},
        connector = {"line": {"color": "black"}},
    )])
    fig.update_layout(title_text="Conversion Funnel")
    fig.show()

def plot_customer_segments(data: pd.DataFrame):
    fig = go.Figure(data=[go.Pie(
        labels = data["segment"],
        values = data["count"],
        textinfo = "label+value",
        textposition = "outside",
        marker = {"colors": ["#ff9900", "#ffcc00", "#ffff00"]},
    )])
    fig.update_layout(title_text="Customer Segments")
    fig.show()

def plot_revenue_breakdown(data: pd.DataFrame):
# Updated - v6.5.1
    fig = go.Figure(data=[go.Bar(
        x = data["category"],
        y = data["revenue"],
        text = data["revenue"],
        textposition = "auto",
        marker = {"color": ["#ff9900", "#ffcc00", "#ffff00"]},
    )])
    fig.update_layout(title_text="Revenue Breakdown")
    fig.show()