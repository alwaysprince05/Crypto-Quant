"""Reusable Streamlit layout components."""

from __future__ import annotations

import streamlit as st
import plotly.graph_objects as go

from ui.theme import ACCENT, ACCENT_2, COLORS


def page_header(title: str, subtitle: str, badge: str = "SIMULATION") -> None:
    st.markdown(
        f"""
        <div style="
            display:flex; align-items:flex-start; justify-content:space-between;
            margin-bottom: 1.25rem; flex-wrap: wrap; gap: 1rem;
        ">
            <div>
                <p style="
                    margin:0 0 0.35rem 0; font-size:0.72rem; letter-spacing:0.14em;
                    text-transform:uppercase; color:{COLORS['muted']};
                ">Crypto-Quant · Research Terminal</p>
                <h1 style="
                    margin:0; font-size:2.1rem; font-weight:800;
                    background: linear-gradient(90deg, #fff 0%, {ACCENT} 100%);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                ">{title}</h1>
                <p style="margin:0.5rem 0 0 0; color:{COLORS['muted']}; font-size:0.95rem; max-width:640px;">
                    {subtitle}
                </p>
            </div>
            <div style="
                align-self:center; padding:0.45rem 0.9rem; border-radius:999px;
                background: linear-gradient(135deg, rgba(0,229,200,0.12), rgba(124,108,255,0.12));
                border: 1px solid {COLORS['card_border']};
                font-size:0.72rem; font-weight:600; letter-spacing:0.08em; color:{ACCENT};
            ">{badge}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def status_banner(message: str, tone: str = "info") -> None:
    colors = {
        "info": (ACCENT, "rgba(0,229,200,0.08)"),
        "warn": ("#ffd166", "rgba(255,209,102,0.1)"),
        "ok": (COLORS["positive"], "rgba(61,255,154,0.08)"),
    }
    fg, bg = colors.get(tone, colors["info"])
    st.markdown(
        f"""
        <div style="
            padding:0.65rem 1rem; border-radius:10px; margin-bottom:1rem;
            background:{bg}; border:1px solid {COLORS['card_border']};
            color:{fg}; font-size:0.88rem;
        ">{message}</div>
        """,
        unsafe_allow_html=True,
    )


def section(title: str, hint: str | None = None) -> None:
    hint_html = (
        f'<span style="color:{COLORS["muted"]}; font-weight:400; font-size:0.85rem;"> — {hint}</span>'
        if hint
        else ""
    )
    st.markdown(
        f"""
        <h3 style="
            margin: 1.75rem 0 0.85rem 0; font-size: 1.05rem; font-weight: 700;
            color: {COLORS['text']}; border-left: 3px solid {ACCENT};
            padding-left: 0.65rem;
        ">{title}{hint_html}</h3>
        """,
        unsafe_allow_html=True,
    )


def metric_row(items: list[tuple[str, str, str | None]]) -> None:
    """Render metrics: (label, value, delta_or_none)."""
    cols = st.columns(len(items))
    for col, (label, value, delta) in zip(cols, items):
        col.metric(label, value, delta=delta)


def plot_chart(fig: go.Figure, key: str | None = None) -> None:
    st.plotly_chart(fig, width="stretch", key=key)


def page_footer() -> None:
    st.markdown(
        f"""
        <hr style="border:none; border-top:1px solid {COLORS['card_border']}; margin:2rem 0 1rem;" />
        <p style="text-align:center; color:{COLORS['muted']}; font-size:0.78rem; margin:0;">
            Educational simulation only · Not financial advice · Prince Maurya · Crypto-Quant
        </p>
        """,
        unsafe_allow_html=True,
    )


def sidebar_controls(default_symbol: str = "BTC/USDT") -> dict:
    with st.sidebar:
        st.markdown(
            f"""
            <p style="font-size:0.7rem; letter-spacing:0.12em; text-transform:uppercase;
            color:{COLORS['muted']}; margin-bottom:0.25rem;">Controls</p>
            """,
            unsafe_allow_html=True,
        )
        symbol = st.selectbox(
            "Instrument",
            ["BTC/USDT", "ETH/USDT", "SOL/USDT", "BNB/USDT"],
            index=["BTC/USDT", "ETH/USDT", "SOL/USDT", "BNB/USDT"].index(default_symbol)
            if default_symbol in ["BTC/USDT", "ETH/USDT", "SOL/USDT", "BNB/USDT"]
            else 0,
        )
        bars = st.slider("Lookback (bars)", 120, 500, 300, step=20)
        refresh = st.button("Refresh feed", type="primary", width="stretch")
        st.markdown("---")
        st.caption("Synthetic market data for research demos.")
    return {"symbol": symbol, "bars": bars, "refresh": refresh}
