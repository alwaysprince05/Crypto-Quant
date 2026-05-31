"""
Crypto-Quant hub — launch any research dashboard from one place.
Run: streamlit run app.py  (from this directory)
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st

from ui.theme import ACCENT, COLORS, inject_theme

st.set_page_config(page_title="Crypto-Quant Hub", page_icon="◆", layout="wide")
inject_theme()

PROJECTS = [
    ("Crypto Market Making Engine", "Crypto-Market-Making-Engine/app.py", "Bid/ask spreads, inventory, liquidity maps"),
    ("Funding Rate Arbitrage Dashboard", "Funding-Rate-Arbitrage-Dashboard/app.py", "Cross-exchange funding & arb spreads"),
    ("Order Flow Imbalance Predictor", "Order-Flow-Imbalance-Predictor/app.py", "OFI signals & ML confidence"),
    ("Volatility Surface Modeling System", "Volatility-Surface-Modeling-System/app.py", "3D IV surface & volatility smile"),
    ("Market Regime Detection Engine", "Market-Regime-Detection-Engine/app.py", "Bull/bear/panic regime analytics"),
]

st.markdown(
    f"""
    <div style="text-align:center; padding: 2rem 0 1rem;">
        <p style="color:{COLORS['muted']}; letter-spacing:0.14em; text-transform:uppercase; font-size:0.75rem;">
            Crypto-Quant Research Suite
        </p>
        <h1 style="font-size:2.4rem; font-weight:800; margin:0.5rem 0;
            background:linear-gradient(90deg,#fff,{ACCENT}); -webkit-background-clip:text;
            -webkit-text-fill-color:transparent;">Select a terminal</h1>
        <p style="color:{COLORS['muted']}; max-width:520px; margin:0.5rem auto 2rem;">
            Choose a module below. Each opens a dedicated dashboard with live synthetic feeds.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

cols = st.columns(2, gap="large")
for i, (title, path, desc) in enumerate(PROJECTS):
    with cols[i % 2]:
        st.markdown(
            f"""
            <div style="
                background:rgba(14,22,40,0.72); border:1px solid rgba(0,229,200,0.18);
                border-radius:16px; padding:1.25rem; margin-bottom:1rem;
                min-height:140px;
            ">
                <h3 style="margin:0 0 0.5rem; color:#e8edf7;">{title}</h3>
                <p style="margin:0; color:{COLORS['muted']}; font-size:0.88rem;">{desc}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.code(f"streamlit run {path}", language="bash")

choice = st.selectbox("Quick launch command", [p[1] for p in PROJECTS], format_func=lambda p: next(t for t, path, _ in PROJECTS if path == p))
st.markdown(f"From repo root: **`streamlit run {choice}`**")

st.info(
    "Run the command above in your terminal, or open the hub on port 8500 and modules on 8501–8505.",
    icon="💡",
)
