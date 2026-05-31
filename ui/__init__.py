"""Shared Streamlit UI theme and components for Crypto-Quant dashboards."""

from ui.theme import ACCENT, COLORS, chart_layout, inject_theme
from ui.components import metric_row, page_footer, page_header, plot_chart, section, status_banner
from ui import sim_data

__all__ = [
    "ACCENT",
    "COLORS",
    "chart_layout",
    "inject_theme",
    "metric_row",
    "page_footer",
    "page_header",
    "plot_chart",
    "section",
    "status_banner",
    "sim_data",
]
