import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import plotly.graph_objects as go
import streamlit as st

from ui.components import metric_row, page_footer, page_header, plot_chart, section, sidebar_controls, status_banner
from ui.sim_data import funding_arbitrage
from ui.theme import ACCENT, ACCENT_2, ACCENT_3, COLORS, chart_layout, inject_theme

st.set_page_config(page_title="Funding Rate Arbitrage Dashboard", page_icon="⚡", layout="wide")
inject_theme(ACCENT_2)
ctrl = sidebar_controls("ETH/USDT")

page_header(
    "Funding Rate Arbitrage Dashboard",
    "Cross-exchange perpetual funding monitor with spread scanner and ranked carry opportunities.",
    badge="ARB SCANNER",
)
status_banner(f"Scanning {ctrl['symbol']} across 4 venues · hourly funding windows", "info")

df = funding_arbitrage(ctrl["symbol"], max(72, ctrl["bars"] // 4))
latest = df.groupby("exchange").last().reset_index()
best = latest.loc[latest["funding_rate_pct"].idxmax()]
worst = latest.loc[latest["funding_rate_pct"].idxmin()]
spread_bps = (best["funding_rate_pct"] - worst["funding_rate_pct"]) * 100

col1, col2 = st.columns(2, gap="medium")

with col1:
    fig = go.Figure()
    for ex in df["exchange"].unique():
        sub = df[df["exchange"] == ex]
        fig.add_trace(
            go.Scatter(
                x=sub["timestamp"],
                y=sub["funding_rate_pct"],
                mode="lines",
                name=ex,
                line=dict(width=2),
            )
        )
    fig.update_layout(**chart_layout("Funding rate by exchange (%)", 420))
    fig.update_yaxes(title="Funding %")
    plot_chart(fig, key="fund_rates")

with col2:
    bar = go.Figure(
        go.Bar(
            x=latest["exchange"],
            y=latest["funding_rate_pct"],
            marker=dict(
                color=latest["funding_rate_pct"],
                colorscale=[[0, ACCENT], [0.5, ACCENT_2], [1, ACCENT_3]],
            ),
            text=[f"{v:.3f}%" for v in latest["funding_rate_pct"]],
            textposition="outside",
        )
    )
    bar.update_layout(**chart_layout("Latest funding snapshot", 420))
    plot_chart(bar, key="fund_bar")

section("Opportunity desk")
metric_row(
    [
        ("Max arb spread", f"{spread_bps:.1f} bps", f"Long {worst['exchange']} / Short {best['exchange']}"),
        ("Best funding", f"{best['funding_rate_pct']:.3f}%", best["exchange"]),
        ("Worst funding", f"{worst['funding_rate_pct']:.3f}%", worst["exchange"]),
        ("Est. daily carry", f"${spread_bps * 12:.0f}", "Per $1M notional (sim)"),
    ]
)

spread_ts = df.groupby("timestamp")["arb_spread_bps"].first().reset_index()
spread_fig = go.Figure()
spread_fig.add_trace(
    go.Scatter(
        x=spread_ts["timestamp"],
        y=spread_ts["arb_spread_bps"],
        fill="tozeroy",
        line=dict(color=ACCENT_2, width=2),
        fillcolor="rgba(124, 108, 255, 0.2)",
        name="Arb spread (bps)",
    )
)
spread_fig.update_layout(**chart_layout("Cross-venue funding arb spread", 360))
plot_chart(spread_fig, key="fund_spread")

ranked = latest.sort_values("funding_rate_pct", ascending=False)
ranked["rank"] = range(1, len(ranked) + 1)
section("Exchange ranking")
st.dataframe(
    ranked[["rank", "exchange", "funding_rate_pct", "open_interest"]],
    width="stretch",
    hide_index=True,
)
page_footer()
