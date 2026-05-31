import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import plotly.graph_objects as go
import streamlit as st
from sklearn.cluster import KMeans
import pandas as pd

from ui.components import metric_row, page_footer, page_header, plot_chart, section, sidebar_controls, status_banner
from ui.sim_data import market_regime
from ui.theme import ACCENT, ACCENT_2, ACCENT_3, COLORS, chart_layout, inject_theme

st.set_page_config(page_title="Market Regime Detection Engine", page_icon="🔮", layout="wide")
inject_theme("#ffd166")
ctrl = sidebar_controls("ETH/USDT")

REGIME_COLORS = {
    "Bull": ACCENT,
    "Bear": COLORS["negative"],
    "Accumulation": ACCENT_2,
    "Panic": ACCENT_3,
}

page_header(
    "Market Regime Detection Engine",
    "Classify bull, bear, accumulation, and panic states with volatility and momentum overlays.",
    badge="REGIME AI",
)
status_banner(f"Regime classifier · {ctrl['symbol']} · clustering + rule labels", "info")

df = market_regime(ctrl["symbol"], ctrl["bars"])
counts = df["regime"].value_counts()
current = df["regime"].iloc[-1]

col1, col2 = st.columns(2, gap="medium")

with col1:
    price_fig = go.Figure()
    for regime in REGIME_COLORS:
        mask = df["regime"] == regime
        if not mask.any():
            continue
        sub = df[mask]
        price_fig.add_trace(
            go.Scatter(
                x=sub["timestamp"],
                y=sub["price"],
                mode="markers",
                name=regime,
                marker=dict(color=REGIME_COLORS[regime], size=5, opacity=0.7),
            )
        )
    price_fig.update_layout(**chart_layout("Price colored by detected regime", 420))
    plot_chart(price_fig, key="reg_price")

with col2:
    vol_fig = go.Figure()
    vol_fig.add_trace(
        go.Scatter(
            x=df["timestamp"],
            y=df["realized_vol"],
            fill="tozeroy",
            line=dict(color=ACCENT_2, width=2),
            fillcolor="rgba(124, 108, 255, 0.2)",
            name="Realized vol",
        )
    )
    vol_fig.update_layout(**chart_layout("Rolling realized volatility", 420))
    plot_chart(vol_fig, key="reg_vol")

section("Regime dashboard")
metric_row(
    [
        ("Current regime", current, None),
        ("Bull share", f"{100 * counts.get('Bull', 0) / len(df):.0f}%", None),
        ("Panic share", f"{100 * counts.get('Panic', 0) / len(df):.0f}%", None),
        ("Momentum", f"{df['momentum'].iloc[-1]:+.3f}", "10-bar"),
    ]
)

mom_fig = go.Figure()
mom_fig.add_trace(
    go.Bar(
        x=df["timestamp"],
        y=df["momentum"],
        marker_color=[REGIME_COLORS.get(r, "#888") for r in df["regime"]],
        name="Momentum",
    )
)
mom_fig.update_layout(**chart_layout("Momentum by regime", 340))
plot_chart(mom_fig, key="reg_mom")

feat = df[["realized_vol", "momentum"]].dropna()
if len(feat) > 10:
    km = KMeans(n_clusters=4, random_state=42, n_init=10).fit(feat)
    df.loc[feat.index, "cluster"] = km.labels_
    cl_fig = go.Figure()
    cl_fig.add_trace(
        go.Scatter(
            x=feat["realized_vol"],
            y=feat["momentum"],
            mode="markers",
            marker=dict(color=df.loc[feat.index, "cluster"], colorscale="Viridis", size=8),
        )
    )
    cl_fig.update_layout(**chart_layout("Unsupervised feature clusters", 340))
    plot_chart(cl_fig, key="reg_cluster")

dist = pd.DataFrame({"regime": counts.index, "bars": counts.values, "share_pct": (counts / len(df) * 100).round(1).values})
section("Regime distribution")
st.dataframe(dist, width="stretch", hide_index=True)

section("Recent states")
st.dataframe(df.tail(25)[["timestamp", "price", "regime", "realized_vol", "momentum"]], width="stretch", hide_index=True)
page_footer()
