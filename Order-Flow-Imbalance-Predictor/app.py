import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import plotly.graph_objects as go
import streamlit as st
from sklearn.linear_model import LogisticRegression

from ui.components import metric_row, page_footer, page_header, plot_chart, section, sidebar_controls, status_banner
from ui.sim_data import order_flow
from ui.theme import ACCENT, ACCENT_3, COLORS, chart_layout, inject_theme

st.set_page_config(page_title="Order Flow Imbalance Predictor", page_icon="🌊", layout="wide")
inject_theme(ACCENT_3)
ctrl = sidebar_controls("SOL/USDT")

page_header(
    "Order Flow Imbalance Predictor",
    "Microstructure analytics with bid/ask pressure, OFI signals, and short-horizon directional confidence.",
    badge="OFI ENGINE",
)
status_banner(f"Order book pressure model · {ctrl['symbol']} · {ctrl['bars']} bars", "info")

df = order_flow(ctrl["symbol"], ctrl["bars"])
bull = (df["signal"] == "Bullish").sum()
bear = (df["signal"] == "Bearish").sum()
avg_conf = df["confidence"].mean()

col1, col2 = st.columns(2, gap="medium")

with col1:
    price_fig = go.Figure()
    price_fig.add_trace(
        go.Scatter(
            x=df["timestamp"],
            y=df["price"],
            mode="lines",
            name="Price",
            line=dict(color="#fff", width=2),
        )
    )
    price_fig.update_layout(**chart_layout("Price with flow-driven drift", 400))
    plot_chart(price_fig, key="ofi_price")

with col2:
    flow = go.Figure()
    flow.add_trace(
        go.Bar(
            x=df["timestamp"],
            y=df["bid_volume"],
            name="Bid vol",
            marker_color=ACCENT,
            opacity=0.85,
        )
    )
    flow.add_trace(
        go.Bar(
            x=df["timestamp"],
            y=-df["ask_volume"],
            name="Ask vol",
            marker_color=ACCENT_3,
            opacity=0.85,
        )
    )
    flow.update_layout(barmode="relative", **chart_layout("Bid vs ask volume", 400))
    plot_chart(flow, key="ofi_vol")

section("Flow signals")
metric_row(
    [
        ("Mean OFI", f"{df['ofi'].mean():+.3f}", None),
        ("Bullish bars", str(bull), f"{100 * bull / len(df):.0f}%"),
        ("Bearish bars", str(bear), f"{100 * bear / len(df):.0f}%"),
        ("Avg confidence", f"{avg_conf:.1f}%", None),
    ]
)

ofi_fig = go.Figure()
ofi_fig.add_trace(
    go.Scatter(
        x=df["timestamp"],
        y=df["ofi"],
        mode="lines",
        line=dict(color=ACCENT_3, width=2),
        name="OFI",
    )
)
ofi_fig.add_hline(y=0.15, line_dash="dot", line_color=COLORS["positive"], annotation_text="Bull threshold")
ofi_fig.add_hline(y=-0.15, line_dash="dot", line_color=COLORS["negative"], annotation_text="Bear threshold")
ofi_fig.update_layout(**chart_layout("Order flow imbalance index", 340))
plot_chart(ofi_fig, key="ofi_line")

# Lightweight ML demo on OFI features
X = df[["ofi", "bid_volume", "ask_volume"]].values
y = (df["signal"] == "Bullish").astype(int).values
clf = LogisticRegression(max_iter=200).fit(X, y)
proba = clf.predict_proba(X)[:, 1]
conf_fig = go.Figure()
conf_fig.add_trace(
    go.Scatter(
        x=df["timestamp"],
        y=proba * 100,
        mode="lines",
        fill="tozeroy",
        line=dict(color=ACCENT, width=2),
        fillcolor="rgba(0, 229, 200, 0.15)",
        name="P(bullish) %",
    )
)
conf_fig.update_layout(**chart_layout("ML directional confidence", 340))
plot_chart(conf_fig, key="ofi_ml")

section("Signal log")
st.dataframe(
    df.tail(25)[["timestamp", "price", "ofi", "signal", "confidence"]],
    width="stretch",
    hide_index=True,
)
page_footer()
