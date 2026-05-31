"""Visual theme: colors, CSS, Plotly layout defaults."""

ACCENT = "#00e5c8"
ACCENT_2 = "#7c6cff"
ACCENT_3 = "#ff6b9d"

COLORS = {
    "bg_top": "#030508",
    "bg_bottom": "#0a1020",
    "card": "rgba(14, 22, 40, 0.72)",
    "card_border": "rgba(0, 229, 200, 0.18)",
    "text": "#e8edf7",
    "muted": "#8b9bb8",
    "positive": "#3dff9a",
    "negative": "#ff5c7a",
    "chart_grid": "rgba(139, 155, 184, 0.12)",
}

PLOTLY_FONT = "Inter, system-ui, -apple-system, sans-serif"


def inject_theme(accent: str = ACCENT) -> None:
    import streamlit as st

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        .stApp {{
            background: radial-gradient(ellipse 120% 80% at 10% -10%, rgba(0, 229, 200, 0.08), transparent 50%),
                        radial-gradient(ellipse 80% 60% at 90% 0%, rgba(124, 108, 255, 0.1), transparent 45%),
                        linear-gradient(165deg, {COLORS["bg_top"]} 0%, {COLORS["bg_bottom"]} 100%);
            color: {COLORS["text"]};
            font-family: 'Inter', system-ui, sans-serif;
        }}

        [data-testid="stSidebar"] {{
            background: linear-gradient(180deg, rgba(8, 14, 28, 0.98), rgba(6, 10, 20, 0.98));
            border-right: 1px solid {COLORS["card_border"]};
        }}

        [data-testid="stSidebar"] .stMarkdown h1,
        [data-testid="stSidebar"] .stMarkdown h2,
        [data-testid="stSidebar"] .stMarkdown h3 {{
            color: {COLORS["text"]};
        }}

        [data-testid="stMetric"] {{
            background: {COLORS["card"]};
            backdrop-filter: blur(12px);
            border: 1px solid {COLORS["card_border"]};
            border-radius: 14px;
            padding: 1rem 1.1rem;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
        }}

        [data-testid="stMetric"] label {{
            color: {COLORS["muted"]} !important;
            font-size: 0.78rem !important;
            letter-spacing: 0.06em;
            text-transform: uppercase;
        }}

        [data-testid="stMetric"] [data-testid="stMetricValue"] {{
            color: {accent} !important;
            font-weight: 700 !important;
            font-size: 1.55rem !important;
        }}

        div[data-testid="stDataFrame"] {{
            border: 1px solid {COLORS["card_border"]};
            border-radius: 12px;
            overflow: hidden;
        }}

        .stTabs [data-baseweb="tab-list"] {{
            gap: 8px;
            background: transparent;
        }}

        .stTabs [data-baseweb="tab"] {{
            background: {COLORS["card"]};
            border-radius: 10px;
            border: 1px solid {COLORS["card_border"]};
            color: {COLORS["muted"]};
            padding: 0.5rem 1rem;
        }}

        .stTabs [aria-selected="true"] {{
            background: linear-gradient(135deg, rgba(0, 229, 200, 0.15), rgba(124, 108, 255, 0.15)) !important;
            color: {accent} !important;
            border-color: {accent} !important;
        }}

        #MainMenu, footer, header {{ visibility: hidden; }}
        .block-container {{ padding-top: 1.5rem; max-width: 1400px; }}

        h1, h2, h3, h4 {{ font-family: 'Inter', sans-serif !important; letter-spacing: -0.02em; }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def chart_layout(title: str, height: int = 400, accent: str = ACCENT) -> dict:
    return dict(
        template="plotly_dark",
        title=dict(text=title, font=dict(size=15, color=COLORS["text"], family=PLOTLY_FONT)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(8,14,28,0.6)",
        font=dict(family=PLOTLY_FONT, color=COLORS["muted"], size=11),
        height=height,
        margin=dict(l=48, r=24, t=52, b=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=COLORS["muted"]),
        ),
        xaxis=dict(
            gridcolor=COLORS["chart_grid"],
            zerolinecolor=COLORS["chart_grid"],
            linecolor=COLORS["chart_grid"],
        ),
        yaxis=dict(
            gridcolor=COLORS["chart_grid"],
            zerolinecolor=COLORS["chart_grid"],
            linecolor=COLORS["chart_grid"],
        ),
        colorway=[accent, ACCENT_2, ACCENT_3, "#ffd166", "#4cc9f0"],
    )
