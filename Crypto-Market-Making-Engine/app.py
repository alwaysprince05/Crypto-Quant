import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression

from ui.components import metric_row, page_footer, page_header, plot_chart, section, sidebar_controls, status_banner
from ui.sim_data import liquidity_matrix, market_making
from ui.theme import ACCENT, ACCENT_2, COLORS, chart_layout, inject_theme

st.set_page_config(page_title="Crypto Market Making Engine", page_icon="📊", layout="wide")
inject_theme()
ctrl = sidebar_controls("BTC/USDT")

page_header(
    "Crypto Market Making Engine",
    "Inventory-aware quoting simulator with spread dynamics, liquidity heatmaps, and execution analytics.",
)
status_banner(f"Feed: {ctrl['symbol']} · {ctrl['bars']} minute bars · synthetic institutional tape", "info")

df = market_making(ctrl["symbol"], ctrl["bars"])
rng = np.random.default_rng(42)

col1, col2 = st.columns(2, gap="medium")

with col1:
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["timestamp"],
            y=df["ask"],
            fill=None,
            mode="lines",
            name="Ask",
            line=dict(color=ACCENT_2, width=1.2),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=df["timestamp"],
            y=df["bid"],
            fill="tonexty",
            mode="lines",
            name="Bid band",
            line=dict(color=ACCENT, width=1.5),
            fillcolor="rgba(0, 229, 200, 0.12)",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=df["timestamp"],
            y=df["mid"],
            mode="lines",
            name="Mid",
            line=dict(color="#fff", width=2),
        )
    )
    fig.update_layout(**chart_layout("Quote ladder · Mid & spread", 420))
    plot_chart(fig, key="mm_quotes")

with col2:
    z = liquidity_matrix(rng)
    heat = go.Figure(
        data=go.Heatmap(
            z=z,
            colorscale=[
                [0, "#0a1020"],
                [0.35, "#1a3a5c"],
                [0.65, ACCENT_2],
                [1, ACCENT],
            ],
            colorbar=dict(title="Depth"),
        )
    )
    heat.update_layout(**chart_layout("Order book liquidity heatmap", 420))
    plot_chart(heat, key="mm_heat")

section("Desk metrics")
metric_row(
    [
        ("Session PnL", f"${df['pnl'].iloc[-1]:,.2f}", f"{df['pnl'].iloc[-1] - df['pnl'].iloc[-20]:+.0f}"),
        ("Avg spread (bps)", f"{df['spread_bps'].mean():.2f}", None),
        ("Inventory", f"{int(df['inventory'].iloc[-1])} lots", None),
        ("Fill volume", f"{int(df['volume'].sum()):,}", None),
    ]
)

section("Predictive layer", "Linear mid-price trend")
X = np.arange(len(df)).reshape(-1, 1)
model = LinearRegression().fit(X, df["mid"].values)
pred = model.predict(X)
forecast = go.Figure()
forecast.add_trace(
    go.Scatter(x=df["timestamp"], y=df["mid"], name="Mid", line=dict(color=ACCENT, width=2))
)
forecast.add_trace(
    go.Scatter(
        x=df["timestamp"],
        y=pred,
        name="Model",
        line=dict(color=ACCENT_2, dash="dot", width=2),
    )
)
forecast.update_layout(**chart_layout("Mid-price vs model fair value", 360))
plot_chart(forecast, key="mm_forecast")

clusters = KMeans(n_clusters=3, random_state=42, n_init=10).fit(df[["mid", "spread_bps"]])
df["cluster"] = clusters.labels_
cluster_fig = go.Figure()
cluster_fig.add_trace(
    go.Scatter(
        x=df["mid"],
        y=df["spread_bps"],
        mode="markers",
        marker=dict(
            color=df["cluster"],
            colorscale=[[0, ACCENT], [0.5, ACCENT_2], [1, "#ffd166"]],
            size=7,
            opacity=0.75,
        ),
        name="Regimes",
    )
)
cluster_fig.update_layout(**chart_layout("Spread vs price regimes", 360))
plot_chart(cluster_fig, key="mm_cluster")

section("Recent tape")
st.dataframe(
    df.tail(20)[["timestamp", "mid", "bid", "ask", "spread_bps", "inventory", "pnl"]],
    width="stretch",
    hide_index=True,
)
page_footer()
