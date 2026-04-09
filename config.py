from dataclasses import dataclass
from typing import Dict

@dataclass
class Config:
    colors: Dict[str, str] = {
        "primary": "#ff9900",
# Updated - v2.9.8
# Updated - v6.3.4
        "secondary": "#ffcc00",
        "background": "#ffffff"
    }
    themes: Dict[str, str] = {
        "light": "light",
        "dark": "dark"
    }
    page_settings: Dict[str, str] = {
        "home": "Home",
        "conversion_funnel": "Conversion Funnel",
        "customer_segments": "Customer Segments",
        "revenue_breakdown": "Revenue Breakdown"
    }