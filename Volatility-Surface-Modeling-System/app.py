import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import plotly.graph_objects as go
import streamlit as st

from ui.components import metric_row, page_footer, page_header, plot_chart, section, sidebar_controls, status_banner
from ui.sim_data import volatility_surface
from ui.theme import ACCENT, ACCENT_2, chart_layout, inject_theme

st.set_page_config(page_title="Volatility Surface Modeling System", page_icon="🧊", layout="wide")
inject_theme("#4cc9f0")
ctrl = sidebar_controls("BTC/USDT")

page_header(
    "Volatility Surface Modeling System",
    "Implied volatility surface, smile/skew slices, and synthetic options chain analytics.",
    badge="IV SURFACE",
)
status_banner(f"Options chain sim · {ctrl['symbol']} · Black-Scholes style synthetic IV", "info")

strikes, tenors, z, chain = volatility_surface(ctrl["symbol"])
atm_iv = chain.loc[chain["strike_pct"].between(99, 101), "iv_pct"].mean()
skew = chain[chain["tenor_days"] == 30]["iv_pct"].max() - chain[chain["tenor_days"] == 30]["iv_pct"].min()

tab1, tab2, tab3 = st.tabs(["3D Surface", "Volatility smile", "Options chain"])

with tab1:
    surface = go.Figure(
        data=[
            go.Surface(
                x=strikes * 100,
                y=tenors,
                z=z * 100,
                colorscale=[
                    [0, "#0a1020"],
                    [0.4, "#1e5a8a"],
                    [0.7, ACCENT_2],
                    [1, ACCENT],
                ],
                colorbar=dict(title="IV %"),
            )
        ]
    )
    layout = chart_layout("Implied volatility surface", 520)
    layout["scene"] = dict(
        xaxis_title="Strike %",
        yaxis_title="Tenor (days)",
        zaxis_title="IV %",
        bgcolor="rgba(0,0,0,0)",
    )
    surface.update_layout(**layout)
    plot_chart(surface, key="vol_3d")

with tab2:
    smile = go.Figure()
    for t in tenors[::2]:
        sub = chain[chain["tenor_days"] == t]
        smile.add_trace(
            go.Scatter(
                x=sub["strike_pct"],
                y=sub["iv_pct"],
                mode="lines+markers",
                name=f"{t}d",
                line=dict(width=2),
            )
        )
    smile.update_layout(**chart_layout("Volatility smile by tenor", 400))
    smile.update_xaxes(title="Strike (% of spot)")
    smile.update_yaxes(title="IV %")
    plot_chart(smile, key="vol_smile")

with tab3:
    section("Chain metrics")
    metric_row(
        [
            ("ATM IV (avg)", f"{atm_iv:.1f}%", None),
            ("30d skew", f"{skew:.2f}%", "Wing − ATM"),
            ("Strikes", str(len(strikes)), None),
            ("Tenors", str(len(tenors)), None),
        ]
    )
    st.dataframe(chain.head(40), width="stretch", hide_index=True)

page_footer()
